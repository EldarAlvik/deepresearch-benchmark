"""Topic, provider and evidence entry points."""
from base import *

def picker(label,ident,items):
    options="".join(f'<option value="{h(v)}">{h(l)}</option>'for v,l in items)
    return f'<label class="select">{icon("filter")}<select id="{ident}" aria-label="{h(label)}">{options}</select>{icon("down")}</label>'

def topics_page(s):
    lead="Compare how the reports answered each question. Follow any report to the grades, reviewer comments and claims checked against the literature."
    rows=[]
    for t,item in s.topics.items():
        pp=s.ranked(t)
        leader=pp[0]
        switched=leader!=item["views"]["secondary"][0][0]
        codes=s.authors(t)
        ids=" ".join(" ".join((r,s.codes[r]["archive_label"],s.codes[r]["provider"]))for r in codes)
        label=f'{t} {item["title"]} {QUESTIONS[t]} {ids}'
        scores="".join((f'<span class="topic-grade {TAGS[p]}"><span>{logo(p)} {p}</span><b>{fmt(s.val(t,p))}</b></span>'if p in pp else
            f'<span class="topic-grade absent"><span>{p}</span><b>—</b></span>')for p in FAMILIES)
        rows.append(f'''<a href="{topic(t)}" class="topic-line" data-search="{h(label)}" data-count="{len(codes)}" data-shared="{int(len(pp)==3)}" data-lead="{h(leader)}" data-changes="{int(switched)}">
        <span class="tid">{t}</span><div><h3>{h(item["title"])}</h3><p>{h(QUESTIONS[t])}</p></div>
        <div class="topic-scores">{scores}</div>{icon("chevron")}</a>''')
    filters=picker("Topic filter","scope",[("all","All topics"),("shared","All three authors"),("changed","Leader changed")]+[(p,p+" leads")for p in FAMILIES])
    return page("Research topics","topics",lead,
        intro("15 topics · 37 reports","Research topics",lead)+f'''<div class="shell">
        <div class="search-row js-only"><label class="search">{icon("search")}<input id="topic-search" type="search" placeholder="Search questions, providers or report codes" aria-label="Search questions, providers or report codes"></label>{filters}
        <span id="match-count" role="status">15 topics</span></div>
        <div class="topic-list">{"".join(rows)}<p class="no-results" id="empty" hidden>No topics match this search. <button class="link" id="clear-search">Clear filters</button></p></div>
        {note("Scores are external individual means out of 10. A dash means that provider did not submit a report for that topic. For topic 03, each provider’s score averages two reports.")}
        <section class="block">{callout("Why are some comparisons missing Google?","Google submitted reports on five topics. Its reviewer still assessed all 37 reports. Compare all three authors only on the five shared topics.","methods.html#coverage","Study design","book")}</section>
        </div>''')

def score_grid(s,t):
    cols=[]
    for p in s.ranked(t):
        cols.append([family(p),*[fmt(s.val(t,p,v))for v in ("primary","secondary","combined")],fmt(s.val(t,p,"primary","reliability"))])
    return table(["Author","Individual","Comparative","60/40","Reliability"],cols,"External scores per provider in this topic","topic-grid")

def read_ref(s,r,run):
    j=run[0]
    own=audit.PROVIDERS[j]==s.codes[r]["provider"]
    return f'<a class="review-ref" href="{report(r,run)}">{JUDGE[j]} · {run}{" · own provider" if own else ""}{icon("corner")}</a>'

def paper_entry(s,r,show_author=True):
    q=s.codes[r]
    p=q["provider"]
    notes=s.topics[q["topic"]]["members"][r]["notes"]
    short=q["archive_label"].replace("-"," · ")
    title=family(p,short) if show_author else f'<h3>{h(short)} · {r}</h3>'
    code=f'<a class="mono" href="{report(r)}">{r}</a>' if show_author else ""
    return f'''<article class="entry {TAGS[p]}" id="file-{r}"><div class="entry-head">{title}{code}<div class="grade-badge"><b>{fmt(s.report_value(r))}</b><span> / 10</span></div></div>
    <div class="two"><div><h4>What to take away</h4><p>{h(notes["strength"])}</p>{read_ref(s,r,notes["strength_review"])}</div>
    <div><h4>What to question</h4><p>{h(notes["caution"])}</p>{read_ref(s,r,notes["caution_review"])}</div></div>
    <div class="entry-foot">{arrow(report(r),"See six reviews and claim checks")}</div></article>'''

def topic_page(s,t):
    q=s.topics[t]
    pp=s.ranked(t)
    first=pp[0]
    lead=QUESTIONS[t]
    cap=f'{len(q["members"])} reports · {len(q["members"])*6} assessments'
    delta=s.val(t,pp[0])-s.val(t,pp[1])
    verdict=f'{first} leads by {fmt(delta)} points on individual reviews.'
    comp=q["views"]["secondary"][0][0]
    verdict+=f' {comp} leads in the side-by-side reviews.' if first!=comp else ' The same provider leads in the side-by-side reviews.'
    if len(pp)<3:
        verdict+=' Google did not submit a report on this question.'
    if t=="03":
        verdict+=' Each author supplied two variants. Both count equally within that author.'
    content="".join(paper_entry(s,r)for r in s.authors(t))
    head="Reading recommendation" if t!="11"else "Audit recommendation"
    example=callout("Follow a real disagreement","Change a model’s error rates and see why two reviewers reached different verdicts on the same calculation.","example.html","Worked example","book")if t=="06"else ""
    rubric=table(["Category","Weight"]+[p for p in pp],[[f"{j}. {h(n)}",str(s.r["weights"][j-1])+"%"]+[fmt(s.val(t,p,"primary","c"+str(j)))for p in pp]for j,n in enumerate(s.cat,1)],
       "External individual category scores","regular")
    pos=list(s.topics).index(t)
    prev_t=list(s.topics)[pos-1];next_t=list(s.topics)[(pos+1)%len(s.topics)]
    return page(q["title"],"topics",lead,
        intro("Topic "+t+" · "+cap,q["title"],lead,("topics.html","All research topics"))+f'''
        <div class="shell reading">
        <aside class="recommend"><h3>{head}</h3><p>{h(s.ideas[t])}</p></aside>
        <section class="compact"><h2>How the reports scored</h2><p>{verdict}</p>
        {score_grid(s,t)}{note('All scores exclude the author’s own reviewer. Reliability uses the first three individual criteria. Gaps use unrounded scores. <a href="methods.html#ranking">Scoring rules</a>')}
        </section>
        <section class="compact"><h2>What each report adds</h2><p>These notes were written before author names were revealed. Some refer to same-provider reviews. Each link leads to that reviewer’s evidence.</p>
        {content}{example}</section>
        <section class="compact"><h2>Category scores</h2><p>Two external reviewers per report, graded individually on a 10-point scale.</p>{rubric}</section>
        <div class="chapter-nav"><a class="back" href="{topic(prev_t)}">{icon("left")}Topic {prev_t}</a>{arrow(topic(next_t),"Topic "+next_t)}</div></div>''',"story")

def category_rows(s,tag,p):
    rows=[]
    others=[q for q in s.panels[tag]["sources"] if q!=p]
    for n,name in enumerate(s.cat,1):
        x=s.mean(tag,p,"c"+str(n))
        ref=mean(s.mean(tag,q,"c"+str(n))for q in others)
        rows.append(f'''<li class="{TAGS[p]}"><span>{h(name)}</span><div class="rail"><span style="width:{float(x)*10:.4f}%"></span><i style="left:{float(ref)*10:.4f}%" aria-label="Peer mean {fmt(ref)}"></i></div><b>{fmt(x)}</b><span>{sign(x-ref)}</span></li>''')
    return '<ul class="category-list">'+"".join(rows)+'</ul>'

def profile(s,p):
    f=FOCUS[p];t=f["example"];tag="shared-5";block=s.panels[tag]
    total=sum(x["provider"]==p for x in s.codes.values())
    tt=[k for k,v in s.topics.items() if p in v["sources"]]
    other=[k for k in FAMILIES if k!=p]
    e=block["evidence"][p]["primary"]["required"]
    code=f["code"]
    stats=[(fmt(s.mean(tag,p)),"Overall"),(fmt(s.mean(tag,p,"reliability")),"Reliability"),
           (fmt(s.mean(tag,p,"c8")),"Breadth"),(fmt(s.mean(tag,p,"c9")),"Practical value")]
    stat="".join(f'<div><dt>{name}</dt><dd>{x}</dd></div>'for x,name in stats)
    grid=[]
    for k in tt:
        codes=s.topics[k]["sources"][p]
        links=" &nbsp; ".join(f'<a class="code-link" href="{report(r)}">{r}</a>'for r in codes)
        grid.append([f'<a href="{topic(k)}">{k} · {h(s.topics[k]["title"])}</a>',fmt(s.val(k,p)),fmt(s.val(k,p,"secondary")),fmt(s.val(k,p,"primary","reliability")),links])
    links="".join(family(q)for q in other)
    scope=f"Archive labels include {PRODUCT[p]}. These identify the provider family. Exact model versions and generation settings were not independently verified."
    return page(p+" research profile","index",f["strength"],f'''
    <header class="shell intro">
    <a class="back" href="overview.html#rankings">{icon("left")}All providers</a>
    <div class="overline">{total} reports · {len(tt)} topics</div>
    <h1 class="provider-title">{logo(p)}{p}</h1><p class="lead">{h(scope)}</p></header>
    <div class="shell">
    <div class="feature-pair two"><div><h3>Strength</h3><p>{h(f["strength"])}</p></div><div><h3>Limitation</h3><p>{h(f["caution"])}</p></div></div>
    <section class="compact"><div class="section-title"><h2>On the five shared topics</h2>{arrow(trace(p),"Trace the overall score")}</div>
    <dl class="stats">{stat}</dl><p>External individual means out of 10. Each of the five shared topics counts once.</p></section>
    <section class="compact under"><div><div class="overline">Example · Topic {t}</div><h2>{h(f["title"])}</h2>
    <p>{h(f["detail"])}</p><p>{h(f["counter"])}</p>{arrow(report(code),"Review the evidence for "+code)}
    </div><div><h3>Category breakdown</h3><p class="small">Bars run from 0 to 10. A tick marks the other two authors’ average. The last number is the difference from that average.</p>
    {category_rows(s,tag,p)}</div></section>
    <section class="compact two"><article class="lite"><h3>Source support</h3><p>Of {e["traceable"]} traceable claim-to-source links, reviewers checked {e["checked"]}. Of those, {e["supporting"]} fully supported the claim ({prob(e["full_support_per_checked"])}).</p><p>{e["with_support"]} of the {e["checks"]} required claim checks had at least one fully supporting citation. The sample was targeted.</p>{arrow("methods.html#citations","Compare citation coverage")}</article>
    <article class="lite"><h3>Same-provider grades</h3><p>The {JUDGE[audit_key(p)]} reviewer’s average grade for {p} reports differed from the two other reviewers by {sign(s.gap(tag,p,"individual"))} points individually and {sign(s.gap(tag,p,"comparative"))} points comparatively.</p><p>The overall ranking excludes those scores. The gaps cannot establish intent.</p>{arrow("preference.html","Explore reviewer differences")}</article></section>
    <section class="compact"><h2>Every {p} report</h2><p>Both scoring conditions exclude the author’s reviewer. Follow the report codes to the six assessments of each manuscript.</p>
    {table(["Research topic","Individual","Comparative","Reliability","Report codes"],grid,"Topics for "+p,"regular")}
    </section><div class="chapter-nav"><span>Other providers</span>{links}</div></div>''',TAGS[p]+" profile")

def audit_key(p):
    return next(k for k,v in audit.PROVIDERS.items()if v==p)
