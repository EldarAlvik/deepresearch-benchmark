"""Check all pages, anchors and decoded release evidence. No requests or server."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re,sys
from urllib.parse import urlsplit,unquote
from zipfile import ZipFile
import io
from verify import check, digest, RELEASE, RELEASE_SHA, BLIND

ROOT=Path(__file__).resolve().parents[1]
PRIVATE=re.compile(r"(?i)(?:[A-Z]:[\\/]+users[\\/]|/[cC]/Users/|ResearchBenchmark[\\/]|[\\/]AppData[\\/]|[\\/]\.t3[\\/]|node:delegated-task|t3-thread:|StudyHarness-All-Research\.zip|[?&](?:x-amz-signature|auth|token|access_token|api_key|x-goog-signature)=|data:image/|[a-z]:[\\/]+(?:windows|temp)[\\/])")
def scan(name,b):
    if name.endswith('.woff2'):return
    if name.endswith('.zip'):
        with ZipFile(io.BytesIO(b)) as z:
            for k in z.namelist():scan(k,z.read(k))
        return
    text=b.decode('utf-8-sig')
    check(not PRIVATE.search(text),"Possible private string in "+name)
    check("\ufffd" not in text or name not in ['index.html','topics.html'],"Undecodable text in "+name)

class Inspector(HTMLParser):
    def __init__(self,name):
        super().__init__()
        self.name=name
        self.refs=[]
        self.ids=set()
        self.counts=Counter()
        self.meta={}
        self.class_totals=Counter()
        self.external=0
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        self.counts[tag]+=1
        self.class_totals.update((d.get("class")or"").split())
        if 'id'in d:
            key=d['id']
            check(key and key not in self.ids,"Duplicate ID "+self.name+" "+str(key))
            self.ids.add(key)
        if tag=="html":check(d.get("lang")=="en","Language")
        if tag=="img":check("alt" in d,"Image alt missing")
        if tag=="meta":self.meta[d.get("name",d.get("http-equiv",""))]=d.get("content","")
        if tag in ("iframe","object","embed","base"):raise ValueError("Unexpected content in "+self.name)
        for k,url in attrs:
            if k.startswith("on"):raise ValueError("Inline event "+self.name)
            if k not in ("href","src","action","poster"):continue
            check(url and not url.startswith(("\\","//","/")),"Non-relative path "+str(url))
            u=urlsplit(url)
            if u.scheme:
                check(tag=="a" and u.scheme=="https" and u.hostname and not u.username,"Unexpected external asset or link")
                self.external+=1
                if d.get("target")=="_blank":check("noopener" in d.get("rel",""),"External tab isolation")
            else:
                self.refs.append((unquote(u.path) or self.name, unquote(u.fragment)))
    def end(self):
        self.close()
        check(self.counts["title"]==1 and self.counts["h1"]==1,"Title or heading missing in "+self.name)
        check(self.meta.get("viewport"),"Unresponsive "+self.name)
        if self.name!="advanced.html":
            check("connect-src 'none'" in self.meta.get("Content-Security-Policy",""),"Content policy")
            check(self.meta.get("description"),"Description")
        if self.name.startswith("report-"):
            check(self.class_totals["assessment"]==6 and self.class_totals["claim"]>=90,"Review coverage in "+self.name)

def check_site(root):
    root=root.resolve()
    files={p.relative_to(root).as_posix():p for p in root.rglob("*")if p.is_file()}
    check("index.html"in files and ".nojekyll"in files,"Site entry points")
    check(not any(p.is_symlink()or not p.resolve().is_relative_to(root)for p in files.values()),"Unexpected file link")
    check(len(set(k.casefold()for k in files))==len(files),"Case collision")
    check(not any(k.endswith((".writing",".building",".pyc",".log"))for k in files),"Unexpected residue")
    check(digest(files["data/"+RELEASE].read_bytes())==RELEASE_SHA,"Untrusted release")
    pages={}
    for n,p in files.items():
        raw=p.read_bytes()
        scan(n,raw)
        if n.endswith(".html"):
            page=Inspector(n)
            page.feed(raw.decode());page.end()
            pages[n]=page
    missing=[]
    total=Counter()
    for name,pg in pages.items():
        total.update(pg.class_totals)
        for f,frag in pg.refs:
            if f not in files or (frag and (f not in pages or frag not in pages[f].ids)):
                missing.append((name,f,frag))
    check(not missing,"Broken links "+str(missing[:12])+" of "+str(len(missing)))
    check(len(pages)==68 and len([p for p in pages if p.startswith("report-")])==37,"Pages")
    check(total['assessment']==222 and total['claim']==5390 and total["work"]==13961,"Evidence census")
    for url in re.findall(r'url\("([^"]+)"\)',files["assets/style.css"].read_text(encoding="utf-8")):
        check("assets/"+url in files,"Missing CSS asset")
    with ZipFile(files["data/"+RELEASE]) as z:
        unmasked=json.loads(z.read("Results.json"))
        with ZipFile(io.BytesIO(z.read(BLIND)))as zz:
            data=json.loads(zz.read("Blind-data.json"))
        for row in data["assessments"]:
            idset=pages["report-"+row["code"]+".html"].ids
            for q in row["claims"]:
                check(row["run"]+"-"+q["claim_id"]in idset,"Claim link missing")
            check(row["run"]+"-grades"in idset,"Grade link missing")
        for k,p in files.items():
            if k.startswith("data/")and k.split("/")[-1]in z.namelist() and k!="data/SHA256SUMS.txt":
                check(p.read_bytes()==z.read(k.split("/")[-1]),"Modified study export")
        check(files['advanced.html'].read_bytes()==z.read('Dashboard.html'),"Original interactive dashboard changed")
        check(len(unmasked["attribution"])==37,"Attribution")
    manifest=(root/"data/SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    checks={s.split("  ")[1]:s.split("  ")[0]for s in manifest}
    check(set(checks)=={p.removeprefix("data/")for p in files if p.startswith("data/")and not p.endswith("SHA256SUMS.txt")},"Download inventory")
    for fn,v in checks.items():check(digest(files["data/"+fn].read_bytes())==v,"Wrong digest "+fn)
    print(f"{len(pages)} pages, {len(files)} files and {sum(len(q.refs)for q in pages.values()):,} local links, anchors and assets checked.")
    print("All 222 reviews and 5,390 claim anchors resolve. All 13,961 source records present.")
    print(f"{sum(q.external for q in pages.values()):,} outbound links checked for safe URL syntax only. No network requests.")

if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("directory",nargs="?",type=Path,default=ROOT/"docs")
    check_site(arg.parse_args().directory)
