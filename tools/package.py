"""Make deterministic, explicitly scoped offline and source bundles. Never publishes."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED,ZIP_STORED
import gzip,io,json,sys,re
from check_site import check_site, ROOT
from verify import digest,check
sys.path.insert(0,str(ROOT/"site_src"))
from build import outputs, PAPERS

OFFLINE="StudyHarness-website.zip"
SOURCE="StudyHarness-repository.zip"
EXTRA={"assets/"+name for name in [
    "anthropic.svg","openai.svg","google.svg","mark.svg",
    "inter.woff2","Inter-license.txt","newsreader.woff2","newsreader-italic.woff2",
    "Newsreader-license.txt","Lobe-icons-license.txt","site.js","style.css","trace.js"
]} | {"data/StudyHarness-final.zip"}
SOURCE_FILES={"README.md","AGENTS.md","llms.txt","assets/icon.svg",".gitignore",".gitattributes","requirements-build.txt","requirements-test.txt"}
SOURCE_FILES|={"site_src/"+k+".py"for k in ("build","base","agent_data","contract","articles","home","research","evidence","content","illustration","example","verify_page")}
SOURCE_FILES|={"tools/"+k+".py"for k in ("check_site","verify","verify_agent","query","test_agent","test_browser","package")}

def pack(data):
    b=io.BytesIO()
    with ZipFile(b,"w")as z:
        for name,blob in sorted(data.items()):
            check(re.fullmatch(r"[\w./-]+",name) and ".." not in name and not name.startswith("/"),"Unsafe package path")
            info=ZipInfo(name,date_time=(2026,12,31,0,0,0))
            info.external_attr=0o100644<<16
            info.create_system=3
            method=ZIP_STORED if name.endswith((".zip",".woff2"))else ZIP_DEFLATED
            z.writestr(info,blob,compress_type=method,compresslevel=9 if method==ZIP_DEFLATED else None)
    raw=b.getvalue()
    with ZipFile(io.BytesIO(raw))as z:
        check(z.namelist()==sorted(data),"ZIP entries differ")
        check(all(z.read(k)==v for k,v in data.items()),"ZIP bytes differ")
    return raw

def collect():
    docs=ROOT/"docs"
    files=dict(outputs())
    check(all(p.is_file()and p.read_bytes()==raw for p,raw in files.items()),"Stale generated outputs. Run the builder.")
    permitted={p.relative_to(docs).as_posix() for p in files if p.is_relative_to(docs)}|EXTRA
    found={p.relative_to(docs).as_posix()for p in docs.rglob("*")if p.is_file()}
    check(permitted==found,"Website inventory mismatch "+str(permitted^found))
    check_site(docs)
    site={k:(docs/k).read_bytes()for k in permitted}
    source={k:(ROOT/k).read_bytes() for k in SOURCE_FILES}
    source.update({"docs/"+k:v for k,v in site.items()})
    source.update({"papers/"+k:(ROOT/"papers"/k).read_bytes()for k in PAPERS})
    for name,raw in source.items():
        if not name.endswith(".md"):continue
        for href in re.findall(r"\]\(([^)]+)\)",raw.decode()):
            if href.startswith(("https://","#")):continue
            path=((ROOT/name).parent/href.split("#")[0]).resolve()
            check(path.is_relative_to(ROOT),"Escaped Markdown link")
            rel=path.relative_to(ROOT).as_posix()
            check(rel in source or any(x.startswith(rel+"/")for x in source),"Broken repository link "+name+" "+href)
    return site,source

def bulk(site):
    names=["agent.json"]+sorted(k for k in site if k.startswith("api/v1/")and k.endswith(".json")and k!="api/v1/schema.json")
    check(len(names)==json.loads(site["agent.json"])["bulk_records"]["count"],"Record inventory")
    b=io.BytesIO()
    with gzip.GzipFile(filename="",fileobj=b,mode="wb",mtime=0,compresslevel=9)as out:
        for name in names:
            row=json.loads(site[name])
            check(row["path"]==name,"Unexpected record address")
            out.write((json.dumps(row,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode())
    raw=b.getvalue()
    with gzip.GzipFile(fileobj=io.BytesIO(raw),mode="rb")as stream:
        for name,line in zip(names,stream,strict=True):
            check(json.loads(line)==json.loads(site[name]),"JSONL export "+name)
    return raw

def main():
    site,source=collect()
    packages={OFFLINE:pack(site),SOURCE:pack(source),"records.jsonl.gz":bulk(site)}
    packages["SHA256SUMS.txt"]="".join(f"{digest(b)}  {n}\n"for n,b in packages.items()).encode()
    dest=ROOT/"dist"
    check(dest.resolve().parent==ROOT and not dest.is_symlink(),"Dist directory")
    dest.mkdir(exist_ok=True)
    for k,v in packages.items():
        p=dest/k
        if not p.exists()or p.read_bytes()!=v:
            stage=p.with_name(k+".building")
            with stage.open("xb")as f:f.write(v)
            stage.replace(p)
        check(p.read_bytes()==v,"Write failed "+k)
    print(f"Packaged {len(site)} site files and {len(source)} repository files.")
    print(packages["SHA256SUMS.txt"].decode().strip())

if __name__=="__main__":main()
