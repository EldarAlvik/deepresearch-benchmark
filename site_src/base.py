"""Presentation helpers for a portable, script-optional collection of static pages."""
from pathlib import Path
import sys
from html import escape
from fractions import Fraction as F
from collections import defaultdict
import re, json, math
from statistics import mean

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/"docs"
sys.path.insert(0,str(ROOT/"tools"))
import verify as audit
from content import *

def h(x):
    return escape(str(x),quote=True)

def fmt(x):
    return audit.out_of_ten(F(x))

def sign(x):
    return ("+" if F(x)>0 and fmt(x)!="0.00" else "")+fmt(x).replace("-","−")

def precise(x):
    x=F(x)
    return f"{float(x):.6f}".rstrip("0").rstrip(".")

def ordered(d):
    return sorted(d,key=lambda p:(-F(d[p]),p))

def prob(x):
    return fmt(100*F(x))+"%"

def save_json(data):
    return json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":")).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")

class Study:
    def __init__(self):
        archive=DOCS/"data"/audit.RELEASE
        self.release,self.blind,self.r,self.d=inputs=audit.load(archive)
        audit.verify_scores(*inputs)
        self.panels=self.r["panels"]
        self.topics=self.r["topics"]
        self.codes=self.r["attribution"]
        self.cat=self.r["categories"]
        self.docs=self.r["registered"]["documents"]
        self.ideas={x["topic"]:x["reason"] for x in audit.read_csv(self.release["Topic-priorities.csv"])}
        self.grades=defaultdict(list)
        for x in sorted(self.d["assessments"],key=lambda a:(a["condition"]!="individual",a["run"])):
            self.grades[x["code"]].append(x)

    def val(self,t,p,view="primary",metric="overall"):
        return F(self.docs[t][metric]["by_source"][p][view])

    def report_value(self,r,view="primary",metric="overall"):
        return F(self.docs[self.codes[r]["topic"]][metric]["report"][r][view])

    def ranked(self,t):
        return ordered({p:self.val(t,p) for p in self.topics[t]["sources"]})

    def authors(self,t):
        return [r for p in self.ranked(t) for r in self.topics[t]["sources"][p]]

    def mean(self,tag,p,metric="overall",view="primary"):
        return F(self.panels[tag]["scores"][metric][view]["mean"][p])

    def gap(self,tag,p,c,k="raw",metric="overall"):
        return F(self.panels[tag]["self"][metric][p][c][k])

ICONS={
    "right":'<path d="M4 12h16m-7-7 7 7-7 7"/>',
    "left":'<path d="M20 12H4m7 7-7-7 7-7"/>',
    "corner":'<path d="M6 18 18 6M6 6h12v12"/>',
    "chevron":'<path d="m9 5 7 7-7 7"/>',
    "down":'<path d="m5 9 7 7 7-7"/>',
    "download":'<path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/>',
    "book":'<path d="M12 6C9 4 6 4 2 4v15c4 0 7 0 10 2 3-2 6-2 10-2V4c-4 0-7 0-10 2Zm0 0v15"/>',
    "verify":'<path d="m12 2 8 3v6c0 5-3 8-8 11-5-3-8-6-8-11V5l8-3Z"/><path d="m8.5 11.6 2.5 2.6 4.8-5"/>',
    "info":'<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-9v.5"/>',
    "menu":'<path d="M3 6h18M3 12h18M3 18h18"/>',
    "search":'<circle cx="10.5" cy="10.5" r="7.5"/><path d="M16 16l5 5"/>',
    "copy":'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/>',
    "check":'<path d="m5 12 4 4 10-10"/>',
    "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "grid":'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "hash":'<path d="M4 9h17M3 15h17M10 3 7 21M17 3l-3 18"/>',
    "file":'<path d="M5 2h10l4 4v16H5zM14 2v5h5M9 12h6m-6 4h6"/>',
    "filter":'<path d="M3 7h5m4 0h9M3 17h10m4 0h4"/><circle cx="10" cy="7" r="2"/><circle cx="15" cy="17" r="2"/>'
}
def icon(k):
    return f'<svg aria-hidden="true" class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

def logo(p):
    return f'<img class="logo" width="26" height="26" alt="" src="assets/{TAGS[p]}.svg">'

def family(p,sub="",link=True):
    inner=logo(p)+f'<span><strong>{p}</strong>'+(f'<small>{h(sub)}</small>'if sub else "")+'</span>'
    return (f'<a href="{TAGS[p]}.html" class="family">{inner}</a>' if link else f'<span class="family">{inner}</span>')

def nav_item(page,link,title):
    cur=' aria-current="page"' if page==link else ''
    path="overview.html#rankings"if link=="index"else link+".html"
    return f'<a{cur} href="{path}">{title}</a>'

def brand():
    return '<a class="brand" href="index.html"><img alt="" width="30" height="32" src="assets/mark.svg">StudyHarness</a>'

def page(title,section,description,body,cls="",script=""):
    links="".join(nav_item(section,src,title)for src,title in [
        ("index","Rankings"),("topics","Research topics"),("preference","Self-preference"),("methods","Methods")])
    v=' aria-current="page"' if section=="verify"else ""
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{h(description)}"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; object-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'none'; form-action 'none'">
<title>{h(title)} · StudyHarness</title>
<link rel="alternate" type="application/json" href="agent.json" title="Benchmark data">
<link rel="service-desc" type="application/json" href="openapi.json" title="Read-only OpenAPI description">
<link rel="describedby" type="text/plain" href="llms.txt" title="Agent guide">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css">
<script src="assets/site.js" defer></script>{script}
</head>
<body class="{cls}">
<a href="#main" class="skip">Skip to content</a>
<header class="top"><div class="shell mast">{brand()}
<nav id="nav" aria-label="Main">{links}</nav>
<a{v} class="verify-link" href="verify.html">{icon('verify')}<span>Verify results</span></a>
<button type="button" class="hamburger js-only" aria-controls="nav" aria-label="Menu" aria-expanded="false">{icon("menu")}</button></div></header>
<main id="main">{body}</main>
<footer><div class="shell"><div class="foot-top"><div>{brand()}<p>Independent study of AI research on human learning.<br>Study release dated 31 December 2026.</p></div>
<nav aria-label="More resources"><a href="agent.json">Agent JSON</a><a href="study.html">Full study</a><a href="example.html">Example</a><a href="topics.html">Report index</a><a href="methods.html#limits">Limitations</a><a href="verify.html#files">Data &amp; code</a><a href="about.html">About &amp; credits</a></nav></div>
<div class="end"><span>Study 02 &nbsp; / &nbsp; 37 reports &nbsp; / &nbsp; 15 topics</span><a href="#main">Back to top ↑</a></div></div></footer>
</body></html>
"""

def intro(tag,title,lead,back=None,extra="",cls=""):
    link=f'<a class="back" href="{back[0]}">{icon("left")}{h(back[1])}</a>' if back else ""
    return f'<header class="intro shell {cls}">{link}<div class="overline">{h(tag)}</div><h1>{h(title)}</h1><p class="lead">{h(lead)}</p>{extra}</header>'

def button(url,label,ico="right",secondary=False):
    return f'<a class="btn{" secondary" if secondary else ""}" href="{url}">{h(label)}{icon(ico)}</a>'

def arrow(url,text):
    return f'<a class="more" href="{url}">{h(text)}{icon("right")}</a>'

def callout(title,para,url="verify.html",cta="Verify results",ico="verify"):
    return f'<aside class="callout"><div class="ico-pad">{icon(ico)}</div><div><h3>{h(title)}</h3><p>{para}</p></div>{arrow(url,cta)}</aside>'

def table(headers,rows,caption,cls="",left=1):
    head="".join(f'<th scope="col">{k}</th>'for k in headers)
    b=[]
    for row in rows:
        audit.check(len(row)==len(headers), "Column count "+caption)
        fields=[f'<th scope="row">{row[0]}</th>']
        for i,cell in enumerate(row[1:],1):
            attr=' class="al"' if i<left else ""
            fields.append(f'<td{attr}>{cell}</td>')
        b.append("<tr>"+"".join(fields)+"</tr>")
    return f'<div class="scroll" role="region" tabindex="0" aria-label="{h(caption)}"><table class="{cls}"><caption class="sr">{h(caption)}</caption><thead><tr>{head}</tr></thead><tbody>{"".join(b)}</tbody></table></div>'

def note(text):
    return f'<div class="note">{icon("info")}<span>{text}</span></div>'

def trace(p,t=None):
    return 'verify.html?provider='+TAGS[p]+('&amp;topic='+t if t else '')+'#trace'

def topic(t):
    return "topic-"+t+".html"

def report(r,run=""):
    return "report-"+r+".html"+("#"+run if run else "")

def section_title(kicker,title,action=""):
    return f'<div class="section-title"><div><div class="overline">{h(kicker)}</div><h2>{h(title)}</h2></div>{action}</div>'
