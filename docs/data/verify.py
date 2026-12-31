"""Independent offline checks for StudyHarness. Standard Python only. No archive code is run."""
import argparse
import csv
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
from statistics import mean, median
from zipfile import ZipFile

RELEASE = "StudyHarness-final.zip"
RELEASE_SHA = "11f0091fe9b0cb7fef81c064d8461246df142de2a7b938bf1d495766b7bd810b"
BLIND = "StudyHarness-blind-156.zip"
BLIND_SHA = "b4ed8d509198f5676b6874a856e2b54991db99a60cc100c412393fb40d02813e"
PROVIDERS = {"G": "Google", "H": "Anthropic", "O": "OpenAI"}
WEIGHTS = (17, 13, 10, 10, 9, 9, 7, 5, 7, 6, 4, 3)
CONDITIONS = ("individual", "comparative")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def read_csv(raw):
    return list(csv.DictReader(StringIO(raw.decode("utf-8-sig"), newline="")))


def checked_archive(raw, expected):
    check(digest(raw) == expected, "Unexpected archive SHA-256. No archived code was executed.")
    with ZipFile(BytesIO(raw)) as z:
        names = z.namelist()
        hashes = {}
        for line in z.read("SHA256SUMS.txt").decode().splitlines():
            checksum, name = line.split("  ", 1)
            check(name not in hashes and re.fullmatch("[0-9a-f]{64}", checksum), "Bad manifest entry")
            hashes[name] = checksum
        check(len(set(names)) == len(names) == len(hashes) + 1, "Duplicate or missing file")
        check(set(names) == set(hashes) | {"SHA256SUMS.txt"}, "Archive inventory changed")
        contents = {n: z.read(n) for n in hashes}
    for name, blob in contents.items():
        check(digest(blob) == hashes[name], "Failed embedded hash for " + name)
    return contents


def load(path):
    archive = checked_archive(path.read_bytes(), RELEASE_SHA)
    frozen = checked_archive(archive[BLIND], BLIND_SHA)
    result = json.loads(archive["Results.json"])
    check(result["blind_zip_sha256"] == BLIND_SHA, "Wrong blind release")
    check(result["attribution_sha256"] == digest(archive["Attribution.csv"]), "Wrong attribution")
    return archive, frozen, result, json.loads(frozen["Blind-data.json"])


def recalculate(grades):
    check(len(grades) == len(WEIGHTS) and sum(WEIGHTS) == 100, "Rubric size")
    q = [F(str(v)) for v in grades]
    check(all(1 <= x <= 10 and (10*x).denominator == 1 for x in q), "Grade out of range or precision")
    weighted = [v*w for v,w in zip(q, WEIGHTS)]
    whole = sum(weighted)
    research = sum(weighted[:3])
    score = {
        "overall": whole/100, "reliability": research/40,
        "no_citation": (whole-weighted[1])/87, "equal": mean(q),
        "practical": q[8], "citation": q[1],
        "science_emphasis": (whole+research)/140,
        "application_emphasis": (whole+weighted[8]+weighted[9])/113
    }
    return {**score, **{f"c{i+1}":v for i,v in enumerate(q)}}


def out_of_ten(value):
    n = abs(F(value))*100 + F(1,2)
    k = n.numerator // n.denominator
    return ("-" if value < 0 and k else "") + f"{k//100}.{k%100:02}"


def verify_scores(archive, frozen, result, data):
    """Reconstruct the provider tables directly from the masked category scores."""
    labels = read_csv(archive["Attribution.csv"])
    by_id = {a["code"]: a for a in labels}
    check(len(labels) == len(by_id) == 37 and data["authors"] is None and data["complete"], "Study scope")
    check(tuple(data["weights"]) == WEIGHTS, "Changed weighting")
    check(result["attribution"] == by_id, "Unmatched labels")
    per_topic = {}
    for row in labels:
        per_topic.setdefault(row["topic"], {}).setdefault(row["provider"], []).append(row["code"])
    check(sorted(per_topic) == [f"{x:02}" for x in range(2,17)], "Topics")
    for t, pp in per_topic.items():
        check({r for ids in pp.values() for r in ids} == set(data["topics"][t]["codes"]), "Topic codes")
        check(all(len(x) == (2 if t == "03" else 1) for x in pp.values()), "Variant balance")
    grid, runs, claims = {}, {}, set()
    metrics = list(recalculate([5]*12))
    counts = {"required":0, "extra":0}
    for a in data["assessments"]:
        r, who, condition = a["code"], PROVIDERS[a["run"][0]], a["condition"]
        key = (r, who, condition)
        check(r in by_id and by_id[r]["topic"] == a["topic"] and key not in grid, "Duplicate or misassigned grade")
        check([q["name"] for q in a["categories"]] == data["categories"], "Wrong category labels")
        grade = grid[key] = recalculate([q["score"] for q in a["categories"]])
        check(grade == {m:F(x) for m,x in a["exact"].items()}, "Mismatched grade "+str(key))
        runs.setdefault(a["run"], []).append(a)
        check(sum(q["group"] == "required" for q in a["claims"]) == 15, "Required sample")
        for q in a["claims"]:
            addr = (a["run"],r,q["claim_id"])
            check(addr not in claims, "Duplicate claim")
            claims.add(addr)
            counts[q["group"]] += 1
    check(counts == {"required":3330, "extra":2060}, "Claim census")
    check(set(grid) == {(r,j,c) for r in by_id for j in PROVIDERS.values() for c in CONDITIONS}, "Incomplete grid")
    check(len(runs) == 156 and all(sum(k.startswith(j) for k in runs)==52 for j in PROVIDERS), "Reviewer coverage")
    for session, rows in runs.items():
        a = rows[0]
        expected = [a["code"]] if a["condition"] == "individual" else data["topics"][a["topic"]]["codes"]
        check(sorted(x["code"] for x in rows) == sorted(expected), "Session coverage "+session)
    tracked = read_csv(archive["Assessment-scores.csv"])
    check(len(tracked)==222, "Grade table")
    for x in tracked:
        actual = grid[x["code"],x["reviewer"],x["condition"]]
        check(x["provider"] == by_id[x["code"]]["provider"] and
              actual["overall"]*1000 == int(x["overall_thousandths"]), "Assessment export")
        check(all(F(x["c"+str(i)]) == actual["c"+str(i)] for i in range(1,13)), "Category export")

    def measurements(r, m):
        own = by_id[r]["provider"]
        external = [p for p in PROVIDERS.values() if p != own]
        i, c = [mean(grid[r,p,k][m] for p in external) for k in CONDITIONS]
        all_scores = [grid[r,p,k][m] for p in PROVIDERS.values() for k in CONDITIONS]
        vals = dict(primary=i, secondary=c, combined=(3*i+2*c)/5, pooled_external=(i+c)/2,
                    all=mean(all_scores), median=median(all_scores),
                    all_individual=mean(all_scores[::2]), all_comparative=mean(all_scores[1::2]))
        for view in ("primary","secondary","combined","pooled_external","all","median"):
            frozen_value = result["registered"]["documents"][by_id[r]["topic"]][m]["report"][r][view]
            check(F(frozen_value) == vals[view], "Report score "+r+" "+view)
        return vals

    by_report = {(r,m):measurements(r,m) for m in metrics for r in by_id}
    panel_ids = {
        "shared-5":list(PROVIDERS.values()), "matched-15":["Anthropic","OpenAI"],
        "pair-Anthropic-Google":["Anthropic","Google"], "pair-Google-OpenAI":["Google","OpenAI"]
    }
    rank_rows = read_csv(archive["Rankings.csv"])
    indexed = {(q["panel"],q["metric"],q["view"],q["provider"]):q for q in rank_rows}
    check(len(indexed)==len(rank_rows)==1440, "Rank export")
    gap_rows = read_csv(archive["Self-preference.csv"])
    gaps = {(q["panel"],q["metric"],q["condition"],q["provider"]):q for q in gap_rows}
    check(len(gaps)==len(gap_rows)==360, "Gap export")
    total = gaps_tested = 0
    for tag, names in panel_ids.items():
        doc = result["panels"][tag]
        ts = sorted(t for t,pp in per_topic.items() if set(names) <= set(pp))
        check(doc["topics"] == ts and len(ts) == (15 if tag == "matched-15" else 5), "Panel mismatch")
        for m in metrics:
            for view in next(iter(by_report.values())):
                points = {p:mean(mean(by_report[r,m][view] for r in per_topic[t][p]) for t in ts) for p in names}
                for p,x in points.items():
                    q = indexed[tag,m,view,p]
                    check(x == F(int(q["score_num"]),int(q["score_den"])) == F(doc["scores"][m][view]["mean"][p]),
                          "Rank value "+str((tag,view,p)))
                    check(out_of_ten(x) == q["score"] and int(q["rank"])==1+sum(y>x for y in points.values()),"Rank or rounding")
                    total += 1
            for c in CONDITIONS:
                for p in names:
                    def diff(r):
                        return grid[r,p,c][m]-mean(grid[r,l,c][m] for l in PROVIDERS.values() if l!=p)
                    raw = mean(mean(diff(r) for r in per_topic[t][p]) for t in ts)
                    baseline = mean(mean(diff(r) for k,rr in per_topic[t].items() if k!=p for r in rr) for t in ts)
                    q = gaps[tag,m,c,p]
                    for col,k,v in (("own_minus_external","raw",raw),("adjusted","adjusted",raw-baseline)):
                        check(v==F(doc["self"][m][p][c][k])==F(int(q[col+"_num"]),int(q[col+"_den"])), "Gap "+str((tag,m,c,p)))
                    gaps_tested += 1
    check((total,gaps_tested)==(1440,360),"Incomplete validation")
    return counts


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, help="Path to the StudyHarness release ZIP")
    args=parser.parse_args()
    folder=Path(__file__).resolve().parent
    archive=args.archive or (folder/RELEASE if (folder/RELEASE).exists() else folder.parent/"docs"/"data"/RELEASE)
    contents=load(archive)
    print("Verified both archives and all internal SHA-256 entries.")
    counts=verify_scores(*contents)
    print("Verified 156 accepted sessions, 222 assessments, 37 reports and 15 topics.")
    print(f"Counted {counts['required']:,} required checks and {counts['extra']:,} additional checks.")
    print("Matched 1,440 ranking rows and 360 raw and adjusted self-preference rows.")
    for label in ("shared-5","matched-15"):
        points=contents[2]["panels"][label]["scores"]["overall"]["primary"]["mean"]
        print(label, " | ".join(p+" "+out_of_ten(F(points[p])) for p in sorted(points,key=lambda x:-F(points[x]))))
    print("These checks establish consistency with the pinned release. They do not validate the underlying science.")


if __name__ == "__main__":
    main()
