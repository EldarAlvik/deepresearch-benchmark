"""Verify the static data graph against the frozen release. Uses no network or site generator."""
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify
from verify import check

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
API = "api/v1/"
HASHES = API+"SHA256SUMS.txt"
MEASURES = {"overall","reliability","no_citation","equal","citation","practical","science_emphasis","application_emphasis"}
VIEWS = {"primary","secondary","combined","pooled_external","all","median"}


def point(exact):
    return {"score":rounded(exact),"exact":str(Fraction(exact))}


def rounded(num):
    return float(verify.out_of_ten(Fraction(num)))


def catalog():
    hashes = {}
    for line in (DOCS/HASHES).read_text(encoding="utf-8").splitlines():
        sha, name = line.split("  ",1)
        check(re.fullmatch("[0-9a-f]{64}",sha) and name not in hashes, "Duplicate or invalid manifest entry")
        check(re.fullmatch(r"[a-zA-Z0-9._/-]+",name) and ".." not in name and (DOCS/name).resolve().is_relative_to(DOCS),
              "Invalid manifest path")
        hashes[name] = sha
    expect = {"agent.json","llms.txt","openapi.json"}
    expect.update(p.relative_to(DOCS).as_posix() for p in (DOCS/"api").rglob("*") if p.is_file())
    check(set(hashes)==expect-{HASHES} and len(hashes)==5675,"Unexpected machine file list")
    check((DOCS/"llms.txt").read_bytes()==(ROOT/"llms.txt").read_bytes(),"Guides disagree")
    entries = {}
    for name,sha in hashes.items():
        raw=(DOCS/name).read_bytes()
        check(verify.digest(raw)==sha,"Digest failure "+name)
        if name in {"llms.txt","openapi.json",API+"schema.json"}:
            continue
        record = json.loads(raw)
        check(record["path"]==name and record["schema_version"]=="1.0.0"
              and record["study_id"]=="studyharness-2026-12-31","Identity mismatch "+name)
        entries[name]=record
    check(Counter(x["kind"] for x in entries.values())==dict(index=1,catalog=1,methods=1,provider=3,topic=15,
              report=37,review=222,claim=5390,ranking=2),"Record census")
    spec=json.loads((DOCS/"openapi.json").read_bytes())
    index=entries["agent.json"]
    for k in set(x["kind"] for x in entries.values()):
        check("/"+index["routes"][k] in spec["paths"], "Missing OpenAPI path")
    for url in index["routes"].values():
        if "{" not in url:
            check((DOCS/url).is_file(),"Missing URL "+url)
    check(spec["paths"]["/agent.json"]["get"]["responses"]["200"]["content"]["application/json"]["example"]==index,
          "Outdated OpenAPI example")
    return entries


def check_categories(categories,original,condition):
    check(len(categories)==12,"Incomplete categories")
    for i,c in enumerate(categories,1):
        field=f"c{i}"
        check(c["id"]==field and c["name"]==original["categories"][i-1],"Category numbering")
        check(c=={"id":field,"name":c["name"],**point(condition(field))},"Category mean")


def check_rankings(data,res):
    index=data["agent.json"]
    check(index["release_sha256"]==verify.RELEASE_SHA and index["release"]==res["release"],"Release provenance")
    check([p["panel"]for p in index["panels"]]==["shared-5","matched-15"],"Panel labels")
    check(data[index["example"]["claim_path"]]["claim"]==index["example"]["claim"],"Example")
    for p in index["panels"]:
        tag=p["panel"]
        original=res["panels"][tag]
        scores=original["scores"]
        overall=scores["overall"]
        cut=data[p["ranking_path"]]
        check(cut["panel"]==tag and cut["topic_ids"]==p["topics"]==original["topics"],"Panel scope")
        check(p["omissions_changing_leader"]==overall["primary"]["changes"] and
            cut["primary_leave_one_out"]==overall["primary"]["leave_one_out"],"Removal sensitivity")
        check(p["leader_with_own_individual_grades"]==overall["all_individual"]["ranking"][0],"Internal ranking")
        check(cut["condition_switches"]==original["condition_switches"],"Context sensitivity")
        for c,rows in original["matrix"]["overall"].items():
            for k,row in rows.items():
                check(cut["evaluator_by_author"][c][verify.PROVIDERS[k]]=={name:point(x)for name,x in row.items()},
                      "Reviewer matrix")
        check(set(cut["scores"])==MEASURES,"Missing sensitivity metric")
        for metric,m in cut["scores"].items():
            check(set(m)==VIEWS|{"all_individual","all_comparative"},"Missing sensitivity view")
            for view,s in m.items():
                o=scores[metric][view]
                check(s["order"]==o["ranking"] and s["omissions_changing_leader"]==o["changes"]
                    and s["scores"]=={k:point(v)for k,v in o["mean"].items()},"Ranking "+tag+" "+view)
        order=[q for tier in overall["primary"]["ranking"]for q in tier]
        check(cut["primary"]==p["ranking"] and [v["provider"] for v in cut["primary"]]==order,"Primary ranking")
        for entry in p["ranking"]:
            who=entry["provider"]
            for view in ("primary","secondary","combined"):
                check(entry[view]==rounded(overall[view]["mean"][who]),"Summary grade")
            check(entry["scientific_reliability"]==rounded(scores["reliability"]["primary"]["mean"][who]),"Reliability")
            profile=data[entry["profile"]]
            check(profile["provider"]==who and index["providers"][who]==entry["profile"],"Provider route")
            z=profile["panels"][tag]
            check(z["summary"]==entry and z["topic_ids"]==p["topics"],"Profile figures")
            check_categories(z["primary_categories"],res,lambda m:scores[m]["primary"]["mean"][who])
            for group,counts in z["primary_citation_counts"].items():
                check(counts=={k:v for k,v in original["evidence"][who]["primary"][group].items() if type(v)is int},
                      "Citation counts "+who)
            check(z["self_preference"]["overall"]==cut["grade_changes"][who],"Grade change table")
            for metric,rows in z["self_preference"].items():
                for c,vals in rows.items():
                    baseline=original["self"][metric][who][c]
                    check(all(rounded(baseline[k])==v for k,v in vals.items()),"Self gap "+metric)
                    if metric=="overall":
                        check(entry["raw_gap"][c]==vals["raw"] and entry["severity_adjusted_gap"][c]==vals["adjusted"],
                              "Gap summary")


def check_topics(data,res):
    source=res["registered"]["documents"]
    directory=data[API+"topics.json"]
    check({row["topic"] for row in directory["topics"]}==set(res["topics"]),"Topic inventory")
    by_report={}
    for t in directory["topics"]:
        topic=data[t["path"]]
        key=t["topic"]
        q=res["topics"][key]
        check(topic["topic"]==key and topic["title"]==t["title"]==q["title"] and topic["orders"]==q["views"],"Topic")
        check(set(t["reports"])==set(q["members"]) and {p["provider"]for p in topic["providers"]}==set(q["sources"]),
              "Topic members")
        def numbers(what,group,k):
            def fetch(metric):
                return source[key][metric][group][k]
            check(what["scores"]=={v:point(fetch("overall")[v])for v in VIEWS},"Document scores "+k)
            check(what["scientific_reliability"]==point(fetch("reliability")["primary"]),"Document reliability")
            check_categories(what["primary_categories"],res,lambda m:fetch(m)["primary"])
        for entry in topic["providers"]:
            name=entry["provider"]
            numbers(entry,"by_source",name)
            profile=data[entry["profile"]]
            authored=[row for row in profile["topics"] if row["topic"]==key]
            check(len(authored)==1 and authored[0]["primary"]==entry["scores"]["primary"]
                and authored[0]["authored"]==[r["path"]for r in entry["reports"]],"Profile links")
            for row in entry["reports"]:
                r=row["report"]
                note=q["members"][r]["notes"]
                doc=data[row["path"]]
                check(doc["report"]==r and doc["provider"]==name==res["attribution"][r]["provider"]
                    and doc["topic_path"]==t["path"] and doc["topic"]==key and row["primary"]==doc["scores"]["primary"]
                    and r not in by_report,"Report linkage")
                numbers(doc,"report",r)
                for k,v in doc["interpretation"].items():
                    review=data[v["review_path"]]
                    check(v["text"]==note[k] and review["run"]==note[k+"_review"] and review["report"]==r,"Finding attribution")
                check(len(doc["reviews"])==6,"Incomplete report")
                by_report[r]=doc
    check(set(by_report)==set(res["attribution"]),"Document census")
    return by_report


def check_evidence(data,res,frozen,blind,docs):
    props={x["address"]:x["group_id"]for x in verify.read_csv(frozen["Proposition-keys.csv"])}
    peers=defaultdict(set)
    n_sources=0
    for a in blind["assessments"]:
        code,run=a["code"],a["run"]
        doc=docs[code]
        links=[r for r in doc["reviews"] if r["run"]==run]
        check(len(links)==1,"Review link")
        link=links[0]
        review=data[link["path"]]
        family=verify.PROVIDERS[run[0]]
        keys=dict(report=code,run=run,provider=doc["provider"],topic=a["topic"],condition=a["condition"],
            evaluator=a["evaluator"],evaluator_family=family,same_family=(family==doc["provider"]))
        check(all(link[k]==v==review[k]for k,v in keys.items()) and review["report_path"]==doc["path"],"Assessment key")
        check(all(review[k]==link[k]==point(a["exact"][k])for k in ("overall","reliability")),"Assessment grade")
        check(review["categories"]==[{**q,"score":float(q["score"]),"id":f"c{i}"}for i,q in enumerate(a["categories"],1)],
              "Grade reasoning changed")
        check(review["review"]==a["parts"] and review["coverage"]==a["coverage"] and review["limits"]==a["limits"],
              "Assessment text changed")
        check(len(review["claims"])==len(a["claims"]),"Missing check")
        for group in ("required","extra"):
            sample=[c for c in a["claims"] if c["group"]==group]
            counts=review["counts"][group]
            check(counts["checks"]==len(sample) and Counter(c["verdict"]for c in sample)==counts["verdicts"],"Summary")
            for k in ("traceable","checked","supporting"):
                check(counts[k]==sum(s["retained_"+k]for c in sample for s in c["sources"]),"Link counts")
        for q,meta in zip(a["claims"],review["claims"],strict=True):
            record=data[meta["path"]]
            gid=props["/".join([run,code,q["group"],q["claim_id"]])]
            check(record["evidence"]==q and record["review_path"]==review["path"]
                and all(record[k]==v for k,v in keys.items()),"Claim or source changed")
            check(meta["claim"]==record["claim"]==q["claim_id"] and all(meta[k]==q[k] for k in ("slot","group","verdict"))
                  and meta["proposition_id"]==gid==record["proposition_id"],"Verdict or ID")
            check(record["viewer"]==f"report-{code}.html#{run}-{q['claim_id']}","Claim link")
            check(len(record["source_urls"])==len(q["sources"]) and
                  all(u is None or u.startswith("https://") for u in record["source_urls"]),"Source URL alignment")
            peers[gid].add(record["path"])
            n_sources+=len(q["sources"])
    check(len(peers)==2965 and sum(map(len,peers.values()))==5390 and n_sources==13961,"Evidence census")
    for paths in peers.values():
        for here in paths:
            related=data[here]["related"]
            check({r["path"] for r in related}==paths-{here} and len(related)==len(paths)-1,"Grouping")
            for link in related:
                other=data[link["path"]]
                check(other["evidence"]["verdict"]==link["verdict"] and all(link[k]==other[k]for k in
                    ("report","claim","run","condition","proposition_id")),"Related verdict")
    return {"propositions":len(peers),"source_records":n_sources}


def run():
    release=verify.load(DOCS/"data"/verify.RELEASE)
    verify.verify_scores(*release)
    archive,frozen,res,blind=release
    data=catalog()
    methods=data[API+"methods.json"]
    check([c["weight_percent"]for c in methods["categories"]]==list(verify.WEIGHTS) and
        [c["title"]for c in methods["categories"]]==res["categories"],"Rubric")
    check_rankings(data,res)
    docs=check_topics(data,res)
    summary=check_evidence(data,res,frozen,blind,docs)
    return {"ok":True,"release_sha256":verify.RELEASE_SHA,"records":len(data),
            "kinds":dict(Counter(x["kind"]for x in data.values())),**summary}


if __name__=="__main__":
    try:
        print(json.dumps(run()))
    except (KeyError,TypeError,ValueError,IndexError,OSError) as exc:
        print(json.dumps({"ok":False,"error":str(exc)}),file=sys.stderr)
        raise SystemExit(1)
