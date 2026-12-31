"""Check the standalone JSON interface. Optional --contracts validates JSON Schema and OpenAPI 3.1."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT/"docs"


def check(value, message):
    if not value:
        raise ValueError(message)


def query(*argv, fail=False):
    p=subprocess.run([sys.executable,"-I","-B","-S",str(ROOT/"tools"/"query.py"),*argv],
                     cwd=ROOT.parent,capture_output=True,timeout=60)
    check(p.returncode==(2 if fail else 0),str((argv,p.returncode,p.stderr[:250])))
    if fail:
        check(not p.stdout and "error" in json.loads(p.stderr),"Invalid error response")
        return
    check(not p.stderr,"Unexpected stderr")
    return json.loads(p.stdout)


def cli():
    index=query()
    check(index==query("index")==json.loads((DOCS/"agent.json").read_bytes()),"Entry point")
    check(query("--select","/panels/0/omissions_changing_leader")==["08"],"Sensitivity")
    check(query("--select","/panels/1/ranking/0/primary","index")==7.33,"Pointer")
    check(len(query("topics")["topics"])==15 and len(query("methods")["categories"])==12,"Directory")
    check(len(query("provider","OpenAI")["topics"])==15 and len(query("provider","Google")["topics"])==5,"Coverage")
    check(query("ranking")["primary"]==index["panels"][0]["ranking"],"Default panel")
    check(query("ranking","matched-15")["primary"]==index["panels"][1]["ranking"],"Matched panel")
    check(len(query("topic","3")["providers"][0]["reports"])==2,"Variant grouping")
    check(len(query("report","6d2ce654")["reviews"])==6,"Report")
    review=query("review","6D2CE654","o31")
    check(len(review["categories"])==12 and review["counts"]["required"]["checks"]==15,"Review")
    c=query("claim","6D2CE654","O31","s1")
    check(c["evidence"]["verdict"]=="Partially supported"and len(c["related"])==2,"Evidence")
    filters=["find","--provider","google","--topic","06","--proposition",c["proposition_id"]]
    hits=query(*filters)
    check(len(hits["items"])==3 and hits["next_offset"]is None,"Group coverage")
    first=query(*filters,"--limit","1")
    rest=query(*filters,"--offset",str(first["next_offset"]))
    check(first["items"]+rest["items"]==hits["items"],"Stable pagination")
    found=query(*filters,"--sample","required","--reviewer","OpenAI","--external","--condition","individual",
                "--verdict","partially supported","--text","precision")
    check([hit["path"]for hit in found["items"]]==[c["path"]],"Filtered search")
    citation=query("find","--topic","06","--source","10.1126/science.1199327","--role","cited","--limit","1")
    check(citation["items"][0]["sources"][0]["role"]=="cited","Citation filter")
    for argv in (("report","../../docs"),("topic","1"),("claim","6D2CE654","O31","../S1"),
                 ("claim","6D2CE654","O31","missing"),("review","6D2CE654","G99"),
                 ("ranking","all"),("find","--limit","0"),("find","--verdict","bogus"),
                 ("--select","/panels/-1"),("--select","/missing"),("find","--offset","-1")):
        query(*argv,fail=True)


def contracts():
    from jsonschema import Draft202012Validator
    import openapi_spec_validator as spec
    schema=json.loads((DOCS/"api/v1/schema.json").read_bytes())
    spec.validate(json.loads((DOCS/"openapi.json").read_bytes()))
    Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema)
    count=0
    for line in (DOCS/"api/v1/SHA256SUMS.txt").read_text(encoding="utf8").splitlines():
        path=line.split("  ",1)[1]
        if path in ("llms.txt","openapi.json","api/v1/schema.json"):
            continue
        validator.validate(json.loads((DOCS/path).read_bytes()))
        count+=1
    check(count==5672,"Record count")
    damaged=json.loads((DOCS/"api/v1/claims/6D2CE654/O31/S1.json").read_bytes())
    del damaged["evidence"]["verdict"]
    check(not validator.is_valid(damaged),"Missing verdict accepted")
    print("OpenAPI 3.1 and all 5,672 record schemas passed. A missing verdict was rejected.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contracts",action="store_true")
    opts=parser.parse_args()
    cli()
    print("JSON lookup, filtering, cross-review links, pagination and invalid input checks passed.")
    if opts.contracts:
        contracts()
