"""The overview and interactive, precomputed comparison states."""
from base import *


def rankings(s,tag,cut):
    label,metric,view=CUTS[cut]
    panel=s.panels[tag]
    data=panel["scores"][metric][view]
    authors=ordered(data["mean"])
    rows=[]
    for p in authors:
        n=sum(F(data["mean"][x])>F(data["mean"][p]) for x in authors)+1
        v=F(data["mean"][p])
        other="overall" if cut=="reliability" else "reliability"
        z=panel["scores"][other][view]["mean"][p]
        color=TAGS[p]
        rows.append(f'''<tr data-family="{p}" class="{color}">
<td class="rank-num">{n}</td><th scope="row">{family(p,PRODUCT[p])}</th>
<td><div class="score"><b>{fmt(v)}</b><div aria-hidden="true" class="rail"><span style="width:{float(v)*10:.5f}%"></span></div></div></td>
<td class="impact">{fmt(z)}</td><td class="skill">{ROLE[p]}</td><td class="watch">{WATCH[p]}</td>
<td class="go"><a href="{color}.html" aria-label="Read the {p} profile">{icon("chevron")}</a></td></tr>''')
    displayed={"primary":"Overall","secondary":"Overall","combined":"Overall","all_individual":"Overall","reliability":"Reliability",
               "practical":"Practical","no_citation":"Adjusted","equal":"Equal weights"}[cut]
    second="Overall" if cut=="reliability" else "Reliability"
    context=VIEWS[view][1] if metric=="overall" else {
        "reliability":"Accuracy, citation integrity and evidence quality count in a ratio of 17 to 13 to 10.",
        "no_citation":"Drops the 13% citation category and divides the remaining weighted sum by 0.87.",
        "practical":"Category 9 measures how useful each report was for designing an AI tutor.",
        "equal":"Gives the twelve categories equal weight instead of using the registered weights."
    }[cut]
    intro=DESCRIPTORS[tag]
    short="".join(f'<p><a href="{TAGS[p]}.html">{p}</a> · {ROLE[p]}. Watch for {WATCH[p].lower()}.</p>'for p in authors)
    caution={
        ("shared-5","primary"):"Removing the mastery topic puts Anthropic first. OpenAI keeps its lead in scientific reliability after any single-topic omission.",
        ("matched-15","primary"):"OpenAI leads on 10 of 15 questions. Its lead survives removing any single topic.",
        ("shared-5","secondary"):"Anthropic leads OpenAI by less than 0.01 points before rounding.",
        ("shared-5","all_individual"):"Adding the author’s own reviewer moves Google to first place.",
        ("shared-5","no_citation"):"Google and Anthropic differ by less than 0.01 points. The order uses unrounded grades."
    }.get((tag,cut),f'{authors[0]} stays first in {data["unchanged_first"]} of {panel["n_topics"]} checks that each omit one topic.')
    return f'''<div class="rating-detail" data-set="{tag}" data-cut="{cut}">
<p class="scope-copy">{intro} {context}</p>
<div class="rankbox"><table class="ranks"><caption class="sr">{label} · {panel["n_topics"]} matched topics · grades out of ten</caption>
<thead><tr><th class="rank-num" scope="col">#</th><th scope="col">Provider</th><th scope="col">{displayed} <span class="subunit">/ 10</span></th>
<th class="impact" scope="col">{second}</th><th class="skill" scope="col">Strength</th><th class="watch" scope="col">Watch for</th><th class="go" scope="col"><span class="sr">Profile</span></th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
<details class="compact-takeaways"><summary>Strengths and limitations</summary>{short}</details>
{note(caution+' <a href="methods.html#ranking">How scores work</a> · <a href="verify.html#files">Get the data</a>')}</div>'''

def topic_feature(s,t):
    info=s.topics[t]
    return f'''<a class="study-card" href="{topic(t)}"><div><span class="mono">TOPIC {t}</span>{icon('corner')}</div><h3>{h(info["title"])}</h3>
<p>{h(QUESTIONS[t])}</p><span class="faces">{"".join(logo(p) for p in FAMILIES if p in info["sources"])}<span>{len(info["members"])} reports</span></span></a>'''

def home(s):
    options="".join(f'<option value="{k}">{v[0]}</option>'for k,v in CUTS.items())
    pre="".join(f'<template id="rank-{tag}-{cut}">{rankings(s,tag,cut)}</template>' for tag in DESCRIPTORS for cut in CUTS)
    cards="".join(topic_feature(s,t)for t in ["08","06","10"])
    return page("AI deep research benchmark","index",
        "Compare AI research reports by OpenAI, Google and Anthropic. Read worked examples, inspect reviewer reasoning and reproduce the scores.",
        f'''<div class="hero-band"><section class="hero shell">
<div class="hero-copy"><div class="overline"><span class="ink-line"></span>Independent benchmark <span class="tiny-dot"></span> December 2026</div>
<h1>How good is AI<br><em>deep research?</em></h1>
<p>Three AI reviewers scored 37 anonymous reports on 15 questions about how people learn.</p>
<div class="actions">{button('study.html','Read the study','right')}{button('example.html','See an example','book',True)}</div>
</div>
<div class="cover"><img width="600" height="410" loading="eager" fetchpriority="high" src="assets/plate.svg" alt=""></div></section></div>
<div class="shell">
<section id="rankings" class="overview">
<div class="rank-head"><h2>Provider rankings</h2>
<div class="filter-row js-only"><div class="segment" role="group" aria-label="Topic coverage"><button type="button" data-panel="shared-5" aria-pressed="true">5 shared topics</button><button type="button" data-panel="matched-15" aria-pressed="false">15 matched topics</button></div>
<label class="select">{icon('filter')}<select id="measure" aria-label="Ranking method">{options}</select>{icon('down')}</label></div></div>
<div id="rank-view" aria-live="polite">{rankings(s,"shared-5","primary")}</div>
<noscript>{rankings(s,"matched-15","primary")}<p>More weighting options are in the <a href="study.html">full paper</a>.</p></noscript>{pre}
</section>
<section class="block">{section_title("Read the research","Start with a question",arrow("topics.html","All 15 topics"))}
<div class="three">{cards}</div></section>
<section class="block under"><div>
<div class="overline">What changed the ranking?</div><h2>Who reviews the work matters.</h2>
<p>Google moves from second to first when the author’s own provider gets an equal vote on the five shared topics. The same-family scoring gaps also depend on how strictly each reviewer grades other people’s work.</p>
{arrow("preference.html","See the self-preference analysis")}</div>
<div class="mini-chart"><h3>Effect of adding each provider’s own grade</h3><p>Individual reviews · five shared topics · out of 10</p>
{shift_table(s)}</div></section>
<section class="block">{callout("Follow the numbers","Start with a provider score, inspect the individual grades, then check the original release offline.")}</section>
</div>''',"home")

def shift_table(s):
    tag="shared-5"
    rows=[]
    for p in FAMILIES:
        x=s.mean(tag,p)
        y=s.mean(tag,p,view="all_individual")
        rows.append([family(p),fmt(x),fmt(y),f'<strong>{sign(y-x)}</strong>'])
    return table(["Provider","External","All","Shift"],rows,"Score change after including same-provider grades","mini")
