"""An in-browser worked example backed by the original grade vectors."""
from base import *
from research import picker, audit_key

DATA_FILES={
  "Assessment-scores.csv":"Every assessment and category grade",
  "Attribution.csv":"Archive labels and anonymous report codes",
  "Priority-ranking.csv":"Primary results for the two main comparisons",
  "Rankings.csv":"All panels, ranking rules and exact fractions",
  "Topic-priorities.csv":"Recommendations and leaders by topic",
  "Topic-scores.csv":"Per-topic scores and self-preference gaps",
  "Report-scores.csv":"Scores for the 37 individual manuscripts",
  "Self-preference.csv":"Raw gaps and both severity adjustments",
  "Evaluator-matrix.csv":"Reviewer-by-author score matrix",
  "Common-reviewer.csv":"Comparisons under a single external judge",
  "Pairwise.csv":"Pairwise gaps, wins and ties",
  "Omit-one-topic.csv":"Rankings after dropping each topic",
  "Citation-checks.csv":"Traceability, checked links and support",
  "Evaluator-resources.csv":"Recorded reviewer time and usage",
  "Executive-results.json":"Compact results summary",
  "Results.json":"Complete machine-readable results",
}
def ledger(s):
    rows=[[x["topic"],x["code"],x["run"],x["condition"],[int(10*F(q["score"]))for q in x["categories"]],int(1000*F(x["exact"]["overall"]))] for x in s.d["assessments"]]
    key={"providers":audit.PROVIDERS,"owners":{r:x["provider"] for r,x in s.codes.items()},
        "grades":rows,"w":s.r["weights"],"categories":s.cat,
        "topics":{t:v["title"]for t,v in s.topics.items()},"panels":{}}
    for tag in DESCRIPTORS:
        pan=s.panels[tag]
        key["panels"][tag]={"topics":pan["topics"],"expected":{p:{k:pan["scores"]["overall"][k]["mean"][p]for k in ("primary","secondary")}for p in pan["sources"]}}
    return "const STUDY_GRADES = "+save_json(key)+";\n"

def pretty_bytes(n):
    return f"{n/1_000_000:.1f} MB" if n>=1_000_000 else f"{n/1000:.1f} kB"

def trace_section(s):
    fallback=table(["Topic","OpenAI","Google","Anthropic"],[[f'<a href="{topic(t)}">{t} · {h(s.topics[t]["title"])}</a>']+[fmt(s.val(t,p))for p in FAMILIES]for t in s.panels["shared-5"]["topics"]],"Five shared topics")
    return f'''<section id="trace" class="compact trace">
    <div class="overline">01 · Work through a score</div><h2>From grade to ranking</h2>
    <p>Start with a provider and a topic. The calculation uses unrounded grades throughout. The two external reviewers count equally. Multiple reports by the same author on a topic are averaged before the topic enters the ranking.</p>
    <noscript>{fallback}<p>Enable JavaScript to see the live arithmetic, or follow the topic links to view the underlying grades.</p></noscript>
    <div class="js-only">
    <div class="trace-form">
    <label>Topic set<select id="trace-panel"><option value="shared-5">5 shared topics</option><option value="matched-15">15 matched topics</option></select></label>
    <label>Author<select id="trace-provider"></select></label>
    <label>Condition<select id="trace-cond"><option value="individual">Individual</option><option value="comparative">Comparative</option></select></label>
    <label>Topic<select id="trace-topic"></select></label>
    </div>
    <div class="trace-status" id="trace-status" role="status">Checking the grade ledger…</div>
    <div id="math"></div></div>
    {note("The browser checks this site’s local copy of the grades. To check those data against the blind archive, run the independent verifier in step 3.")}
    </section>'''

def verify_page(s):
    root="data/"+audit.RELEASE
    headline="Pick any score and see how it was calculated. Check a downloaded file in your browser or reproduce the results offline with Python."
    files="".join(f'<li><div><a href="data/{h(k)}" download>{h(k)}</a><p>{h(v)}</p></div><span>{pretty_bytes(len(s.release[k]))}</span><a href="data/{h(k)}" class="save" aria-label="Download {h(k)}" download>{icon("download")}</a></li>'for k,v in DATA_FILES.items())
    return page("Verify the results","verify",headline,
        intro("Data and reproducibility","Verify the results",headline,None,
        f'<div class="actions">{button(root,"Download study ZIP · 18.6 MB","download")}{button("#files","Browse files","down",True)}</div>')+f'''
        <div class="reading shell">
        <div class="jump"><a href="#trace">1. Trace a grade</a><a href="#checksum">2. Check the file</a><a href="#reproduce">3. Reproduce</a><a href="#files">Downloads</a></div>
        {trace_section(s)}
        <section class="compact" id="checksum"><div class="overline">02 · Check the release</div>
        <h2>Is this the same ZIP?</h2><p>Compare your download with the SHA-256 fingerprint of the 31 December 2026 release. Matching bytes establish file integrity. They cannot establish the validity of a scientific claim.</p>
        <div class="hashbox"><div class="row"><span>Expected SHA-256</span><button class="js-only copy" data-copy="expected">{icon("copy")} Copy</button></div><code id="expected">{audit.RELEASE_SHA}</code></div>
        <div class="file-verifier js-only"><label for="file">{icon("verify")} Choose a downloaded ZIP<input type="file" id="file" accept=".zip,application/zip"></label><div id="hash-result" role="status">The file stays on your computer.</div></div>
        <p>For an independent comparison, use a digest you saved through a trusted channel. An attacker able to replace a site could also change the fingerprint shown there.</p>
        </section>
        <section class="compact" id="reproduce"><div class="overline">03 · Recompute offline</div>
        <h2>Rebuild the ranking from the grades</h2>
        <p>Save the <a href="{root}" download>study ZIP</a> and <a href="data/verify.py" download>verify.py</a> in one folder. Inspect the script, then run the command there with Python 3.11 or newer. No third-party packages, network access or provider accounts are needed.</p>
        <div class="codebox"><code id="run-tool">python -I -B -S verify.py</code><button class="copy js-only" data-copy="run-tool">{icon("copy")} Copy</button></div>
        <p>It checks the two archives and their internal manifests without running archived code. It recalculates the category-weighted grades from the blind record and the author table, then compares 1,440 ranking rows and 360 self-preference rows. A mismatch stops the check.</p>
        <details class="part"><summary>Recreate all 21 analytical outputs</summary><div class="detail">
        <p>Once you have verified the archive and reviewed its scripts, extract it to its own folder. Run these commands from that folder. These scripts read the frozen files, rebuild the tables, articles and advanced dashboard in memory, and compare the bytes. The new website is a separate presentation of that release.</p>
        <pre>python -I -B -S -X utf8 reproduce.py
python -I -B -S -X utf8 test_results.py</pre></div></details>
        <details class="part"><summary>What the files cannot verify</summary><div class="detail"><p>The study preserved the masked grades, sample locations, sources and reviewer notes. It does not distribute original manuscripts, private controller records, complete T3 logs or private author keys. The family table is based on the archive labels, which do not authenticate an exact generation model. To audit the scientific reasoning, open a <a href="topics.html">report record</a> and read the source behind an individual claim.</p></div></details>
        </section>
        <section class="compact" id="files"><div class="overline">Study 02 · Release files</div><h2>Data and code</h2>
        <p>For the full study, including Markdown reports, scripts, the original blind release and source ledger, download the ZIP. Single-file exports below are identical to the corresponding files inside it.</p>
        <div class="actions">{button(root,"StudyHarness-final.zip","download")}{button("data/verify.py","Independent verifier","download",True)}</div>
        <ul class="files">{files}</ul>
        <div class="inline-group"><a href="data/SHA256SUMS.txt">File checksums</a><a href="advanced.html">Original interactive dashboard</a><a href="study.html">Full study</a></div>
        </section></div>''',"story verify",'<script defer src="assets/grades.js"></script><script defer src="assets/trace.js"></script>')
