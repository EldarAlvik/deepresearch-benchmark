"""Rebuild the versioned static site using the one pinned study release as its only evidence."""
from base import *
import argparse
from home import home
from agent_data import agent_home,agent_files
from example import walkthrough
from illustration import plate
from research import topics_page,topic_page,profile
from evidence import evidence_page
from verify_page import verify_page,ledger,DATA_FILES
from articles import PAPERS,article,article_links,about,method,preference

def outputs():
    s=Study()
    yield DOCS/".nojekyll",b""
    for name,page_text in (("index",agent_home(s)),("overview",home(s)),("example",walkthrough(s)),("topics",topics_page(s)),("verify",verify_page(s)),
                        ("methods",method(s)),("about",about(s)),("preference",preference(s))):
        yield DOCS/(name+".html"),page_text.encode()
    for p in FAMILIES:
        yield DOCS/(TAGS[p]+".html"),profile(s,p).encode()
    for t in s.topics:
        yield DOCS/topic(t),topic_page(s,t).encode()
    for r in s.codes:
        yield DOCS/report(r),evidence_page(s,r).encode()
    for name,slug in PAPERS.items():
        yield DOCS/(slug+".html"),article(s,name).encode()
        yield ROOT/"papers"/name,article_links(s.release[name].decode(),repo=True).encode()
    yield from agent_files(s)
    yield DOCS/"advanced.html",s.release["Dashboard.html"]
    yield DOCS/"assets"/"plate.svg",plate().encode()
    yield DOCS/"assets"/"grades.js",ledger(s).encode()
    data={k:s.release[k]for k in DATA_FILES}
    data["verify.py"]=(ROOT/"tools"/"verify.py").read_bytes().replace(b"\r\n",b"\n")
    for k,v in data.items():
        yield DOCS/"data"/k,v
    digests={k:audit.digest(v)for k,v in data.items()}
    digests[audit.RELEASE]=audit.RELEASE_SHA
    yield DOCS/"data"/"SHA256SUMS.txt","".join(f"{d}  {k}\n" for k,d in sorted(digests.items())).encode()

def build(check_only=False):
    result=dict(outputs())
    changed=[]
    for path,data in result.items():
        audit.check(path.resolve().is_relative_to(ROOT), "Output location")
        if path.exists()and path.read_bytes()==data:continue
        changed.append(path.relative_to(ROOT).as_posix())
        if check_only:continue
        path.parent.mkdir(exist_ok=True,parents=True)
        stage=path.with_name(path.name+".building")
        with stage.open("xb")as out:out.write(data)
        stage.replace(path)
    unknown={p for p in DOCS.glob("*.html")if p not in result}
    unknown.update(p for p in (DOCS/"api").rglob("*")if p.is_file() and p not in result)
    audit.check(not unknown,"Unexpected generated files "+repr(unknown))
    audit.check(not (changed and check_only),"Generated files differ from release rendering "+str(changed[:15]))
    print(f"{len(result)} generated files, {len(changed)} updated, {len(list(DOCS.glob('*.html')))} static pages.")
    print("Verified the masked score ledger and all published ranking and self-preference rows.")

if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--check",action="store_true",help="Verify generated files in place without writing")
    build(arg.parse_args().check)
