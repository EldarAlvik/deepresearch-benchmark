"""Read one benchmark record or search claim checks. Local files, Python 3.11+, no network or dependencies."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "docs"
API = "api/v1/"
PROVIDERS = ("anthropic", "google", "openai")
PANELS = ("shared-5", "matched-15")


def read(path):
    if not re.fullmatch(r"(agent|api/v1/[a-zA-Z0-9./-]+)\.json", path) or ".." in path:
        raise ValueError("Invalid record path")
    f = (ROOT / path).resolve()
    if not f.is_relative_to(ROOT.resolve()) or not f.is_file():
        raise ValueError("No record at " + path)
    obj = json.loads(f.read_bytes())
    if obj.get("path") != path or obj.get("schema_version") != "1.0.0":
        raise ValueError("Unexpected record or schema at " + path)
    return obj


def select(obj, pointer):
    """Select a single value with an RFC 6901 JSON Pointer."""
    if pointer == "":
        return obj
    if not pointer.startswith("/") or re.search(r"~(?![01])",pointer):
        raise ValueError("Expected a JSON Pointer such as /panels/0/ranking")
    for token in pointer[1:].split("/"):
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(obj, dict) and key in obj:
            obj = obj[key]
        elif isinstance(obj, list) and re.fullmatch("0|[1-9][0-9]*",key) and int(key) < len(obj):
            obj = obj[int(key)]
        else:
            raise ValueError("No such field in this record: " + pointer)
    return obj


def topic(v):
    if not re.fullmatch(r"(0?[2-9]|1[0-6])",v):
        raise argparse.ArgumentTypeError("topic must be 02 through 16")
    return v.zfill(2)


def identifier(regex):
    def check(v):
        if not re.fullmatch(regex,v.upper(),re.ASCII):
            raise argparse.ArgumentTypeError("invalid identifier: " + v)
        return v.upper()
    return check


def matches(text, query):
    return query.casefold() in text.casefold()


def search(a):
    # Use small directory records first. Read a check only when the metadata match.
    catalog = read(API+"topics.json")
    if a.verdict:
        known = read(API+"methods.json")["claim_sampling"]["verdicts"]
        if a.verdict.lower() not in [v.lower() for v in known]:
            raise ValueError("Choose a verdict from " + ", ".join(known))
    for t in catalog["topics"]:
        if a.topic and t["topic"] != a.topic:
            continue
        for code in t["reports"]:
            if a.report and code != a.report:
                continue
            report = read(API+"reports/"+code+".json")
            if a.provider and a.provider != report["provider"].lower():
                continue
            for entry in report["reviews"]:
                if (a.external and entry["same_family"]) or (a.condition and entry["condition"] != a.condition):
                    continue
                if a.reviewer and entry["evaluator_family"].lower() != a.reviewer:
                    continue
                review = read(entry["path"])
                for ref in review["claims"]:
                    if a.sample and ref["group"] != a.sample:
                        continue
                    if a.verdict and ref["verdict"].lower() != a.verdict.lower():
                        continue
                    if a.proposition and a.proposition != ref["proposition_id"]:
                        continue
                    record = read(ref["path"])
                    evidence = record["evidence"]
                    if a.text and not matches(evidence["excerpt"],a.text):
                        continue
                    relevant = [s for s in evidence["sources"] if
                        (not a.role or s["role"] == a.role) and
                        (not a.source or matches(s["normalized_id"]+" "+s["bibliography"],a.source))]
                    if (a.source or a.role) and not relevant:
                        continue
                    output = {k:record[k] for k in ("topic","provider","report","run","evaluator_family","same_family","condition")}
                    excerpt = evidence["excerpt"]
                    yield dict(**output,**ref,excerpt=excerpt[:280],excerpt_truncated=len(excerpt)>280,
                        sources=[dict(role=s["role"],id=s["normalized_id"],support=s["support"]) for s in relevant])


def find(a):
    if a.offset < 0 or not 1 <= a.limit <= 100:
        raise ValueError("offset must be nonnegative and limit must be 1 through 100")
    rows = []
    for i,row in enumerate(search(a)):
        if i < a.offset:
            continue
        if len(rows) == a.limit:
            return dict(items=rows,next_offset=a.offset+a.limit)
        rows.append(row)
    return dict(items=rows,next_offset=None)


def lookup(a):
    if a.command == "find":
        return find(a)
    if a.command in ("index","topics","methods"):
        return read({"index":"agent.json","topics":API+"topics.json","methods":API+"methods.json"}[a.command])
    if a.command == "ranking":
        return read(API+"rankings/"+a.panel+".json")
    if a.command == "topic":
        return read(API+"topics/"+a.topic+".json")
    if a.command == "provider":
        return read(API+"providers/"+a.provider+".json")
    if a.command == "report":
        return read(API+"reports/"+a.report+".json")
    review = read(API+"reviews/"+a.report+"/"+a.run+".json")
    if a.command == "review":
        return review
    for ref in review["claims"]:
        if ref["claim"].casefold() == a.claim.casefold():
            return read(ref["path"])
    raise ValueError("Claim ID not present in this assessment")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def arguments():
    parser = Parser(description=__doc__)
    parser.add_argument("--select",default="",metavar="POINTER",help="Output this JSON Pointer only. Put before command.")
    parser.add_argument("--pretty",action="store_true")
    routes = parser.add_subparsers(dest="command")
    parser.set_defaults(command="index")
    for route in ("index","topics","methods"):
        routes.add_parser(route)
    routes.add_parser("ranking").add_argument("panel",choices=PANELS,default=PANELS[0],nargs="?")
    routes.add_parser("topic").add_argument("topic",type=topic)
    routes.add_parser("provider").add_argument("provider",type=str.lower,choices=PROVIDERS)
    code = identifier("[A-F0-9]{8}")
    for route in ("report","review","claim"):
        p = routes.add_parser(route)
        p.add_argument("report",type=code)
        if route != "report":
            p.add_argument("run",type=identifier("[OGH][0-9]{2}"))
        if route == "claim":
            p.add_argument("claim",type=identifier("[A-Z0-9][A-Z0-9.-]{0,30}"))
    p = routes.add_parser("find",help="Search excerpts and source records. Filters are combined with AND.")
    p.add_argument("--topic",type=topic)
    p.add_argument("--report",type=code)
    p.add_argument("--provider",type=str.lower,choices=PROVIDERS,help="Report author family")
    p.add_argument("--reviewer",type=str.lower,choices=PROVIDERS,help="Reviewer family")
    p.add_argument("--external",action="store_true",help="Exclude same-family reviews")
    p.add_argument("--condition",choices=("individual","comparative"))
    p.add_argument("--sample",choices=("required","extra"))
    p.add_argument("--verdict",help="Exact verdict, ignoring case")
    p.add_argument("--text",help="Case-insensitive substring of a sampled excerpt")
    p.add_argument("--source",help="Substring of a source identifier or bibliographic check")
    p.add_argument("--role",choices=("cited","independent","unavailable"))
    p.add_argument("--proposition",type=str.lower,help="Group ID from a claim or review")
    p.add_argument("--limit",type=int,default=10)
    p.add_argument("--offset",type=int,default=0)
    return parser.parse_args()


def main():
    try:
        a = arguments()
        data = select(lookup(a),a.select)
        out = json.dumps(data,ensure_ascii=False,allow_nan=False,indent=2 if a.pretty else None,
                         separators=None if a.pretty else (",",":"))
        sys.stdout.buffer.write((out+"\n").encode())
        return 0
    except (ValueError,OSError,KeyError,TypeError) as exc:
        sys.stderr.buffer.write((json.dumps({"error":str(exc)})+"\n").encode())
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
