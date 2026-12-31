"""Publish only the accepted, masked, already released evidence. Treat report text as data."""
from base import *
from research import picker
from urllib.parse import urlsplit, quote
from markdown_it import MarkdownIt

# The only clickable scientific references are explicit ledger identifiers.
prose=MarkdownIt("commonmark",{"html":False,"linkify":False}).disable(["image","link","autolink"]).enable("table")
def markdown(raw):
    out=prose.render(str(raw))
    return out.replace("<table>",'<div class="scroll" tabindex="0" role="region" aria-label="Reviewer table"><table>').replace("</table>","</table></div>")

def reference(identifier):
    """Resolve stable identifiers. Other strings and incomplete exports stay plain text."""
    x=identifier.strip()
    if re.fullmatch(r"doi:10[.]\d{3,9}/[^\s]+",x,re.I):
        return "https://doi.org/"+quote(x[4:],safe="/.-_;():%")
    if re.fullmatch(r"arxiv:\d{4}\.\d{4,5}(v\d+)?",x,re.I):
        return "https://arxiv.org/abs/"+x[6:]
    if re.fullmatch(r"pmid:\d+",x,re.I):
        return "https://pubmed.ncbi.nlm.nih.gov/"+x[5:]+"/"
    if re.fullmatch(r"pmc\d+",x,re.I):
        return "https://pmc.ncbi.nlm.nih.gov/articles/"+x.upper()+"/"
    if re.fullmatch(r"eric:e[jd]\d+",x,re.I):
        return "https://eric.ed.gov/?id="+x[5:].upper()
    y=x.removeprefix("url:")
    if y.startswith("https://") and not re.search(r'[\s<>\\\x00-\x1f"\x7f]',y):
        try:
            z=urlsplit(y)
            if (z.hostname and re.fullmatch(r"(?:[a-zA-Z0-9-]+\.)+[A-Za-z]{2,24}",z.hostname)
                    and z.username is None and z.password is None and z.port in (None,443)
                    and not z.hostname.endswith((".local",".internal",".localhost",".invalid"))
                    and not re.search(r"(?i)(?:^|&)(?:token|auth|access_token|key|signature|api_key|session|X-Amz-Signature)=",z.query)):
                return y
        except ValueError:
            pass
    return ""

def src_item(q):
    target=reference(q["normalized_id"])
    ident=h(q["normalized_id"])
    if target:
        ident=f'<a href="{h(target)}" target="_blank" rel="noreferrer noopener">{ident} ↗</a>'
    if not ident:
        ident="No recoverable source identifier"
    role={"cited":"Cited work","independent":"Independent evidence","unavailable":"Attribution unavailable"}[q["role"]]
    support={"supports":"Supports","partial":"Partial support","unchecked":"Unchecked","contradicts":"Contradicts","fails":"Does not support"}[q["support"]]
    if q["role"]=="cited" and not q["retained_traceable"]:
        role={"unavailable":"Original attribution unavailable","context":"Context only · outside citation count",
              "assigned evidence":"Assigned evidence · outside citation count"}[q["attribution"]]
    included=" · Counted as a checked citation" if q["retained_checked"] else ""
    return f'''<li class="work"><div class="source-label">{role} · {h(q["access"])} · {support}{included}</div>
    <div class="work-id">{ident}</div><p>{h(q["basis"])}</p>
    <p class="small">{h(q["bibliography"])}</p><p class="small">{h(q["marker_or_reason"])}</p></li>'''

def claim(s,rec,q):
    r=rec["code"];k=rec["run"]+"-"+q["claim_id"]
    label="Required" if q["group"]=="required" else "Extra"
    label+=" · "+q["slot"].capitalize() if label=="Required" else ""
    checks="".join(src_item(w) for w in q["sources"])
    extra=[("population","Population"),("design","Study design"),("retention_interval","Retention"),("statistics","Statistics"),("generalization","Generalization"),("omitted_limitations","Limits"),("contrary_search_and_result","Contrary evidence")]
    method="".join(f'<dt>{desc}</dt><dd>{h(q[k])}</dd>'for k,desc in extra if q.get(k))
    status=s.d['verdicts'].index(q['verdict'])
    return f'''<details class="claim" id="{h(k)}" data-kind="{q["group"]}" data-verdict="{status}">
    <summary><span class="claim-head"><span class="mono">{h(q["claim_id"])}</span><span>{h(label)}</span><span class="verdict v{status}">{h(q["verdict"])}</span></span>
    <span class="excerpt">{h(q["excerpt"])}</span></summary>
    <div class="claim-body"><a class="anchor" href="#{h(k)}">Link to this check</a>
    <div class="location">{h(q["location"])}</div><h4>Reviewer’s reasoning</h4><p>{h(q["rationale"])}</p>
    <h4>Recorded sources</h4><ul class="sources">{checks}</ul><details class="more-method"><summary>Study details and limits</summary><dl>{method}</dl></details></div>
    </details>'''

def assessment(s,a):
    run=a["run"];r=a["code"];grade=F(a["exact"]["overall"]);author=s.codes[r]["provider"]
    own=audit.PROVIDERS[run[0]]==author
    badge="Own provider" if own else "External"
    q=a["parts"]
    rows=[]
    for j,x in enumerate(a["categories"]):
        data=h(x["name"]);w=s.r["weights"][j]
        num=F(x["score"])
        rows.append(f'''<li><div class="reason-head"><b>{j+1}. {data}</b><span>{w}% weight</span><strong>{fmt(num)}</strong></div>
        <p>{h(x["justification"])}</p><div class="location">{h(x["location"])}</div></li>''')
    selection=f'<p>{h(a["limits"]["selection"])}</p>' if a['limits'].get('selection') else ""
    flags=[h(f) for f in a["limits"]["integrity_flags"]]
    limits=[h(f) for f in a["limits"]["limitations"]]
    notes=(''.join('<li>'+f+'</li>'for f in flags+limits))or'<li>No additional limitations listed.</li>'
    extra=sum(v["group"]=="extra" for v in a["claims"])
    sources="".join(claim(s,a,u)for u in a["claims"])
    vselect="".join(f'<option value="{i}">{h(x)}</option>'for i,x in enumerate(s.d['verdicts']))
    detail=''.join(f'<h4>{h(key)}</h4>{markdown(q[key])}' for key in (
        'Strongest contributions','Most important weaknesses','Most valuable insight','Most concerning scientific claim',
        'Most useful practical recommendation','Most important missing research','Trustworthiness')if key in q)
    return f'''<details class="assessment" id="{run}" data-run="{run}">
    <summary><span class="review-top"><span class="mono">{run}</span><strong>{h(a["evaluator"])}</strong>
    <span class="review-type">{a["condition"].capitalize()} · {badge}</span><b>{fmt(grade)}</b></span></summary>
    <div class="review-body">
    <div class="numbers-line"><span>Weighted grade <strong>{precise(grade)}</strong></span><span>Reliability <strong>{fmt(a["exact"]["reliability"])}</strong></span>
    <span>Local label <strong>{h(a["local_label"])}</strong></span><a href="#{run}">Link to review</a></div>
    <div class="review-text">{markdown(q["Executive assessment"])}</div>
    <details class="part" id="{run}-grades"><summary>12 category grades and justifications</summary><ol class="reason-list">{"".join(rows)}</ol></details>
    <details class="part"><summary>Contributions, weaknesses and recommendations</summary><div class="review-text">{detail}</div></details>
    <details class="part"><summary>Integrity flags and review limitations</summary><div class="review-text"><ul>{notes}</ul>{selection}</div></details>
    <details class="part checks" id="{run}-checks"><summary>Claim checks · 15 required · {extra} extra</summary>
    <div class="claim-controls js-only">
    <label>Find a claim or source<input type="search" placeholder="Words or DOI" class="claim-text"></label>
    <label>Sample<select class="kind"><option value="">All checks</option><option value="required">Required</option><option value="extra">Extra</option></select></label>
    <label>Verdict<select class="status"><option value="">All verdicts</option>{vselect}</select></label>
    <span role="status" class="claim-count">{15+extra} checks</span></div>
    {sources}
    </details>
    </div></details>'''

def evidence_page(s,r):
    a=s.codes[r];t=a["topic"];p=a["provider"];name=s.topics[t]["title"]
    notes=s.topics[t]["members"][r]["notes"]
    grades=s.grades[r]
    by_condition=[]
    formulas=[]
    for cond in audit.CONDITIONS:
        col=[x for x in grades if x["condition"]==cond]
        cells=[]
        used=[]
        for j in ("H","O","G"):
            x=next(x for x in col if x["run"][0]==j)
            grade=F(x["exact"]["overall"])
            if p!=audit.PROVIDERS[j]:
                used.append(grade)
            tag=" (own)"if p==audit.PROVIDERS[j]else ""
            cells.append(f'<a href="#{x["run"]}">{precise(grade)}</a>{tag}')
        x=mean(used)
        audit.check(x==s.report_value(r,"primary"if cond=="individual"else "secondary"),"External mean")
        by_condition.append([cond.capitalize(),*cells,"<strong>"+fmt(x)+"</strong>"])
        formulas.append(f"<b>{cond.capitalize()}</b> &nbsp; ({precise(used[0])} + {precise(used[1])}) ÷ 2 = {precise(x)}")
    cap="Topic "+t+" · "+a["archive_label"]+" · "+r
    totals=sum(len(x["claims"]) for x in grades)
    tabs="".join(assessment(s,x)for x in grades)
    return page(p+" · "+name+" · "+r,"topics","Six reviews of report "+r+" including original grades, justifications and source checks.",
        intro(cap,p+" on "+name[:1].lower()+name[1:],
              "Six masked assessments, 72 category justifications and "+str(totals)+" claim checks. The reviewer from the author’s provider is excluded from the external mean.",
              (topic(t),"Topic "+t+" · "+name))+f'''
        <div class="shell reading">
        <div class="feature-pair two"><div><h3>Contribution</h3><p>{h(notes["strength"])}</p><a class="review-ref" href="#{notes["strength_review"]}">Review {notes["strength_review"]} {icon("down")}</a></div>
        <div><h3>Caution</h3><p>{h(notes["caution"])}</p><a class="review-ref" href="#{notes["caution_review"]}">Review {notes["caution_review"]} {icon("down")}</a></div></div>
        <section class="compact"><h2>Reconstruct this score</h2><p>Open a grade to see the reviewer’s reasoning and the claims they checked.</p>
        {table(["Review","Opus","Astra","Neon","External"],by_condition,"Exact grades and rounded external means")}
        <div class="equations">{"".join("<div>"+b+"</div>"for b in formulas)}</div>
        {arrow(trace(p,t),"Trace this topic to the provider average")}</section>
        <section class="compact"><h2>Review records</h2><p>The archive includes excerpts and report locations. Text below reflects each reviewer’s judgment. Original manuscripts stay private. A source found independently cannot identify the original citation.</p>
        <div class="record-list">{tabs}</div></section>
        {note("The required sample is targeted. Extra checks were selected separately. Neither estimates a whole report’s error rate. Original wording is preserved where shown. Scores above use the validated calculations.")}
        <div class="chapter-nav">{arrow(topic(t),"Compare this topic")}{arrow(TAGS[p]+".html",p+" profile")}</div>
        </div>''',"story evidence")
