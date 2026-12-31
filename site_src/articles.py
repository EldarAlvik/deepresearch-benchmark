"""Narrative pages and citation and reviewer diagnostics."""
from base import *
from markdown_it import MarkdownIt
from evidence import prose

def method(s):
    lead="Three AI reviewers evaluated each report in two settings. The primary ranking uses only individual grades from reviewers outside the author’s provider family."
    rows=[[str(j)+". "+h(n),str(s.r["weights"][j-1])+"%",h(RUBRIC[j-1])]for j,n in enumerate(s.cat,1)]
    judges=[[s.d["evaluator_names"][j],audit.PROVIDERS[j],"37","15","74"]for j in ("H","O","G")]
    cites=[]
    by_claim=[]
    for p in FAMILIES:
        x=s.panels["shared-5"]["evidence"][p]["primary"]["required"]
        cites.append([family(p),x["traceable"],x["checked"],x["supporting"],prob(x["full_support_per_checked"])])
        by_claim.append([family(p),x["checks"],x["with_traceable"],x["with_checked"],x["with_support"]])
    return page("How the study worked","methods",lead,
       intro("Benchmark design","How the study worked",lead)+f'''
       <div class="shell reading">
       <nav class="jump" aria-label="Methods sections"><a href="#coverage">Study design</a><a href="#ranking">Scoring</a><a href="#citations">Citations</a><a href="#limits">Limitations</a></nav>
       <section class="compact" id="coverage"><h2>What was tested?</h2>
       <p>StudyHarness is an AI tutoring project. The research tasks ask how people remember material, recognize when to use it and apply it later. This benchmark evaluates the reports written for that project. It cannot measure how much students actually learned.</p>
       <p>The archive contained 40 reports. We kept the three pilot reports separate. OpenAI and Anthropic each contributed 16 new reports across 15 topics. Google contributed five reports. On long-term understanding, OpenAI and Anthropic each supplied two versions. Four background papers were reference material for the audit question.</p>
       <h3>Compare like with like</h3>
       <p>All three submitted work on <a href="topic-06.html">knowledge graphs</a>, <a href="topic-08.html">mastery</a>, <a href="topic-09.html">interference</a>, <a href="topic-13.html">cross-course learning</a> and <a href="topic-16.html">skill granularity</a>. The wider comparison uses 15 topics, including those five, and covers only OpenAI and Anthropic. Comparing a five-topic average with a 15-topic average would mix different questions.</p>
       <h3>Which models did the grading?</h3>
       {table(["Evaluator","Family","Individual","Comparative","Grades"],judges,"Reviewer configurations and accepted sessions","regular",2)}
       <p>Each individual reviewer saw a single anonymized report and the research prompt. A separate comparative reviewer saw all submissions on one question in rotated order and scored each against the same rubric before comparing them. Each comparison produced multiple grades. In total, 156 accepted sessions yielded 222 assessments.</p>
       <p>Reviewers did independent academic searches. The results were locked before the archive’s provider labels were consulted. Astra and ChatGPT exports were grouped under OpenAI, Claude under Anthropic and Neon under Google. The archive does not authenticate the exact models and reasoning settings used by the writers.</p></section>
       <section class="compact" id="ranking"><h2>How do the grades add up?</h2>
       <p>Reviewers justified each score on a 1–10 scale in tenths. A 5 marks mixed work requiring significant correction, a 7 generally reliable work with meaningful gaps, and a 9 excellent work with minor limitations. The overall score is the sum of the twelve scores multiplied by their weights.</p>
       {table(["Criterion","Weight","What reviewers looked for"],rows,"Twelve rubric weights","rubric")}
       <ol class="steps">
       <li><strong>Remove the own-provider review.</strong> For an OpenAI report, for example, average the individual Opus and Neon grades. Apply the same exclusion separately to comparative reviews.</li>
       <li><strong>Average variants within each topic.</strong> For topic 03, each family gets one topic score even though it has two reports.</li>
       <li><strong>Average topics equally.</strong> Keep exact fractions until display. Rounded scores may look tied when their underlying values differ.</li>
       </ol>
       <p><strong>Scientific reliability</strong> weights accuracy, citation integrity and evidence quality by 17, 13 and 10, then divides their weighted sum by 40. The citation sensitivity check removes the second criterion and rescales the remaining weights by dividing by 0.87.</p>
       <p>The secondary ranking uses the comparative reviews. The 60/40 score combines external individual and comparative grades. That split is an experimental choice. Every alternative preserves the original grades.</p>
       {callout("Try a worked calculation","Check the two external grades for OpenAI’s mastery report, then follow the topic into the overall mean.",trace("OpenAI","08"),"Recalculate")}
       </section>
       <section class="compact" id="citations"><h2>Can you verify the sources?</h2>
       <p>Each required sample was recorded before source checks. The target per report assessment was five central claims, three quantitative claims, three practical claims, two strong claims and two chosen independently of apparent quality. Shortages were redistributed and documented.</p>
       <p>The study retained 3,330 required checks and 2,060 extra checks covering 2,965 distinct propositions. Different reviewers sometimes checked the same claim. These targeted samples cannot estimate an error rate for an entire report.</p>
       <h3>Claim-to-source links</h3>
       <p>For the five shared topics below, only the required samples from external individual reviews count. Each claim can have several sources. A checked link requires identifiable attribution, inspection of at least the abstract and a judgment of support.</p>
       {table(["Author","Traceable","Checked","Full support","Full / checked"],cites,"Claim-to-work links","regular")}
       <h3>Claims with at least one supporting citation</h3>
       <p>This table counts each sampled claim once per reviewer. OpenAI led on support among checked links. Anthropic had one more check with a fully supporting original citation. Differences in traceability matter when comparing these two measures.</p>
       {table(["Author","Required","Traceable","Checked","Full support"],by_claim,"Required checks with citation support","regular")}
       <p>Some exports lost their original hyperlinks. A separately located publication may support a claim without establishing which work was originally cited. Reviewers recorded access and attribution separately. An unavailable link alone does not imply fabrication.</p>
       {arrow("data/Citation-checks.csv","Download all citation counts")}</section>
       <section class="compact" id="limits"><h2>What this study cannot tell us</h2>
       <ul class="steps">
       <li><strong>Five questions support the three-way ranking.</strong> Removing mastery moves Anthropic to first. OpenAI’s reliability lead survives every single-topic omission, but the questions still come from one subject area.</li>
       <li><strong>The same reports were graded repeatedly.</strong> The study has 37 documents. The 222 grades are dependent. Single-topic omissions test sensitivity and do not give confidence intervals.</li>
       <li><strong>The reviewer mix changes by author.</strong> Removing each author’s reviewer leaves a different pair. Order, reviewer, session, date and source access may be confounded. <a href="preference.html">Review the same-provider differences</a>.</li>
       <li><strong>Blinding was imperfect.</strong> Citation markers and figures may have given clues. Sessions used separate packets on a shared operating-system account. Retrospective checks cannot prove complete isolation.</li>
       <li><strong>Eight attempts were excluded.</strong> One included an unauthorized helper request that produced no findings, one missed final lines, and six ended incomplete. The replacements and accepted exceptions are documented in the <a href="study.html#operations">full study</a>.</li>
       <li><strong>Generation settings and total costs are unknown.</strong> Results concern these archived reports. They cannot establish current model performance, an exact generation version or a general ranking across subjects.</li>
       </ul>
       <p>The <a href="verify.html#files">study archive</a> contains the original rubric, blind preregistration, verification protocol, integrity notes and execution records inside StudyHarness-blind-156.zip.</p>
       </section>
       </div>''',"story")

def preference(s):
    title="Do reviewers give their own provider higher grades?"
    lead="On the five shared topics, all three reviewers gave their own provider higher grades on average. The size of the difference depends on the reviewer, the setting and how we account for grading severity."
    tag="shared-5"
    measures={"raw":"Raw gap","adjusted":"Severity adjusted","adjusted_third":"External baseline"}
    def bar(p,c,field):
        x=s.gap(tag,p,c,field)
        w=abs(float(x))*50/1.5
        pos=50-w if x<0 else 50
        return f'<div class="gap-line {TAGS[p]}">{family(p)}<div class="gap-rail"><i style="left:{pos:.5f}%;width:{w:.5f}%"></i></div><b>{sign(x)}</b></div>'
    charts=[]
    for key,label in measures.items():
        pair=[]
        for c in audit.CONDITIONS:
            bars="".join(bar(p,c,key)for p in FAMILIES)
            pair.append(f'<div><h3>{c.capitalize()} reviews</h3>{bars}<div class="gap-scale"><span>−1.5</span><span>0</span><span>+1.5</span></div></div>')
        charts.append(f'<div data-gap-panel="{key}"><h3 class="fallback">{label}</h3><div class="two">{"".join(pair)}</div></div>')
    buttons="".join(f'<button type="button" data-gap-mode="{k}" aria-pressed="{str(k=="raw").lower()}">{v}</button>'for k,v in measures.items())
    rows=[]
    for p in FAMILIES:
        for c in audit.CONDITIONS:
            x=s.panels[tag]["self"]["overall"][p][c]
            rows.append([family(p),c.capitalize(),fmt(x["self"]),fmt(x["external"]),sign(x["raw"]),sign(x["adjusted"]),sign(x["adjusted_third"])])
    pair=[]
    for p in ("OpenAI","Anthropic"):
        for c in audit.CONDITIONS:
            x=s.panels["matched-15"]["self"]["overall"][p][c]
            pair.append([family(p),c.capitalize(),sign(x["raw"]),sign(x["adjusted"]),str(x["positive"])+"/15"])
    shifts=[]
    for p in FAMILIES:
        el=s.panels[tag]["scores"]["overall"]
        shifts.append([family(p),fmt(el["primary"]["mean"][p]),fmt(el["all_individual"]["mean"][p]),fmt(el["secondary"]["mean"][p]),fmt(el["all_comparative"]["mean"][p])])
    return page("Self-preference analysis","preference",lead,intro("Reviewer behavior · 5 shared topics",title,lead)+f'''
    <div class="reading shell">
    <div class="segment gap-switch js-only" role="group" aria-label="Adjustment method">{buttons}</div>
    <section class="gap-block">{"".join(charts)}
    <p class="small">Differences in points on a ten-point scale. A positive value means the own-family grade is higher relative to the selected baseline.</p></section>
    <section class="compact"><h2>Reading the differences</h2>
    <p><strong>Raw gap.</strong> Subtract the mean of the other two reviewers from the same-provider grade on that report. Across the five topics, Neon gave Google reports 0.98 points more than the external mean individually and 1.37 points more in comparisons.</p>
    <p><strong>Severity adjusted.</strong> Subtract the reviewer’s usual gap on rival papers in the same topic. In comparisons, Astra graded OpenAI papers 0.21 above the others but rival papers 1.22 below them. Its adjusted gap rises to +1.43.</p>
    <p><strong>External baseline.</strong> Compare the reviewer only against the other external judge on each rival paper. This removes the rival’s own judge from the baseline. Anthropic’s comparative gap changes sign, showing how much the reference matters.</p>
    {table(["Author","Setting","Own","Others","Raw","Adjusted","External baseline"],rows,"Same-provider comparison on five topics","regular",2)}
    {note("Each adjustment is exploratory. Neither adjustment changes the provider ranking. A gap does not establish recognition, intent or systematic bias.")}
    </section>
    <section class="compact"><h2>What if every reviewer counts?</h2>
    <p>On the five shared topics, giving all three judges equal weight moves Google to first in both conditions. The individual lead changes at an own-provider weight of 19.44%. The comparative lead changes at 24.73%. Each external judge receives half the remaining weight.</p>
    {table(["Author","Individual · external","Individual · all","Comparative · external","Comparative · all"],shifts,"Including same-provider grades","regular")}
    <div class="actions">{button("advanced.html#self","Try different weights","right")}</div>
    </section>
    <section class="compact"><h2>The wider comparison</h2>
    <p>OpenAI and Anthropic both supplied reports on 15 topics. The own-provider differences are smaller across these questions. The positive count shows how often an author’s own reviewer scored above the other two.</p>
    {table(["Author","Setting","Raw","Adjusted","Positive"],pair,"Own-provider gaps for fifteen topics","regular",2)}
    <p>Across all 15 topics, Neon was the only reviewer outside both families. It gave Anthropic 7.35 and OpenAI 7.33 in individual reviews. That narrow reversal is a reminder that excluding each provider’s own scores leaves a different pair of reviewers.</p></section>
    <section class="block">{callout("Inspect all twelve categories","Read the full analysis, including scientific reliability, the common-reviewer check and all category gaps.","reviewer-study.html","Read the analysis","book")}</section></div>''',"story")


PAPERS={"StudyHarness-final.md":"study","Self-preference.md":"reviewer-study","Topic-guide.md":"topic-guide","Findings.md":"summary"}

def article_links(markdown,repo=False):
    def dest(m):
        label=m[1];path=m[2]
        if path in PAPERS:
            target=path if repo else PAPERS[path]+".html"
        elif path in ("StudyHarness-blind-156.zip","README.md"):
            if path.endswith(".zip"):
                label+=" (inside the study ZIP)"
                target="../docs/data/"+audit.RELEASE if repo else "data/"+audit.RELEASE
            else:
                target="../README.md#verification" if repo else "verify.html"
        elif path=="Dashboard.html":
            target="../docs/advanced.html" if repo else "advanced.html"
        elif path.endswith(".csv"):
            target=("../docs/data/" if repo else "data/")+path
        else:
            raise ValueError("Unexpected paper link "+path)
        return f"[{label}]({target})"
    return re.sub(r"\[([^\]\n]+)\]\(([^)]+)\)",dest,markdown)

def article(s,name):
    source=s.release[name].decode()
    title=source.splitlines()[0].removeprefix("# ")
    is_pref=name=="Self-preference.md"
    text=article_links(source)
    md=MarkdownIt("commonmark",{"html":False,"linkify":False}).disable(["image","autolink"]).enable("table")
    html=md.render(text)
    def code_link(m):
        r=m[1]
        return f'<a href="{report(r)}" class="code-link">{r}</a>' if r in s.codes else r
    html=re.sub(r"\b([A-F0-9]{8})\b",code_link,html)
    headers=[]
    def heading(m):
        n=m[1]
        key="operations" if n.startswith("7. Review operations")else "section-"+str(len(headers)+1)
        headers.append(f'<a href="#{key}">{h(n)}</a>')
        return '<h2 id="'+key+'">'+n+'</h2>'
    html=re.sub(r"<h2>([^<]+)</h2>",heading,html)
    html=html.replace("<table>",'<div class="scroll" tabindex="0" role="region" aria-label="Data table"><table>').replace("</table>","</table></div>")
    links='<nav aria-label="In this paper"><strong>In this paper</strong>'+"".join(headers)+'</nav>'
    side=f'<aside class="contents">{links}{arrow("verify.html#files","Data and code")}</aside>'
    return page(title,"preference" if is_pref else "methods",source.splitlines()[3],
                '<div class="shell article-layout">'+side+'<article class="article">'+html+'</article></div>',"story")

def about(s):
    text="StudyHarness is a project about building AI tutors. This site presents a benchmark of research written to inform that work."
    return page("About the benchmark","about",text,intro("Study 02 · December 2026","About this benchmark",text)+f'''
    <div class="shell reading prose">
    <h2>What is independent here?</h2>
    <p>The reports were produced separately. Fresh AI review sessions checked them against a common rubric. The same three provider families participated as authors and reviewers. The primary ranking excludes each author’s own family. A human expert panel did not adjudicate every claim.</p>
    <p>The site uses the 31 December release, built after the blind results were locked. Research questions on the topic pages are plain-language summaries. Reviewer comments and excerpts come from the released evidence. This is an independent presentation of results. Provider names and marks identify their respective owners and do not imply endorsement.</p>
    <h2>Evidence and privacy</h2>
    <p>All scores, interactive controls and downloads work locally. No login, analytics or remote font service is used. Following an external scientific reference will take you to another site. We do not upload files selected for the checksum test.</p>
    <p>The original private manuscripts and controller logs are outside this site. The release supplies anonymous report codes, the archive’s label table, research excerpts, grading records and calculations. The ZIP contains additional masked material for checking the claims.</p>
    <h2>Design credits</h2>
    <p>The illustration depicts three manuscripts. It is decorative. Charts of study data are labeled separately.</p>
    <ul class="steps">
    <li><a href="https://github.com/rsms/inter">Inter</a> from Fontsource 6.0.2 · <a href="assets/Inter-license.txt">SIL Open Font License</a></li>
    <li><a href="https://github.com/productiontype/Newsreader">Newsreader</a> from Fontsource 6.0.3 · <a href="assets/Newsreader-license.txt">SIL Open Font License</a></li>
    <li>Provider symbols from <a href="https://github.com/lobehub/lobe-icons">Lobe Icons</a> 1.107.0 · <a href="assets/Lobe-icons-license.txt">MIT license</a></li></ul>
    {callout("Explore the evidence","Check any grade or download the versioned release for offline analysis.")}
    </div>''',"story")
