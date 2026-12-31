"""An editorial walkthrough of topic 06. Every source pointer goes to a frozen review."""
from base import *

def walkthrough(s):
    refs={"H31-P3":"Mostly supported","G31-C09":"Fully supported","O01-X-BK":"Fully supported",
          "H01-R11":"Mostly supported","O31-S1":"Partially supported","G01-C06":"Unable to verify","H31-C2":"Fully supported"}
    addr={}
    for r in s.authors("06"):
        for a in s.grades[r]:
            for q in a["claims"]:
                k=a["run"]+"-"+q["claim_id"]
                if k in refs:
                    audit.check(q["verdict"]==refs[k],"Check wording "+k)
                    addr[k]=report(r,k)
    def cite(k):
        return f'<a href="{addr[k]}">{JUDGE[k[0]]} · {k} {icon("corner")}</a>'
    notes={
        "OpenAI":("Use the graph to choose the next question",
            "Ask the student to show the missing step. OpenAI also proposed comparing a real prerequisite graph with one whose links were shuffled. If both predict equally well, we still need evidence that the specific links helped.",
            "Opus liked the control but judged one conclusion too certain. A shuffled graph performing as well would leave several possible explanations.",["H31-P3"]),
        "Google":("Check how many predicted links might be false",
            "Google illustrated a problem with rare relationships. A test can perform well on a balanced set of examples and still be wrong about most of the links it suggests in a real course.",
            "Both external reviewers agreed with the conditional arithmetic below. They disagreed on how much support to give the claim because the report assumed the error rates.",["H01-R11","O31-S1"]),
        "Anthropic":("Allow for guesses and slips",
            "A correct answer could be a guess. A wrong answer could be a slip. Anthropic showed how a model trained on student responses can assign implausible probabilities to these possibilities.",
            "Both external reviewers confirmed the reported count of 189 out of 253 fitted skills. That count describes a model parameter crossing a threshold. It does not mean 75% of student diagnoses were wrong.",["G31-C09","O01-X-BK"])
    }
    rows=[]
    for p in FAMILIES:
        title,idea,warning,ids=notes[p]
        rows.append(f'''<article class="case-answer"><div class="row">{family(p)}<span>{fmt(s.val("06",p))} / 10</span></div><h3>{title}</h3><p>{idea}</p><p><strong>Reviewer check.</strong> {warning}</p><div class="case-refs">{"".join(cite(k) for k in ids)}</div></article>''')
    headline="Can a tutor give credit for a skill it never tested?"
    lead="A student gets a physics problem right without showing their work. Should a tutor also mark the algebra behind it as mastered? Three reports approached that decision in different ways."
    return page("An example from knowledge graphs","topics",lead,intro("Worked example · Topic 06",headline,lead,("topic-06.html","Knowledge graphs"))+f'''
    <div class="shell reading">
    <aside class="recommend"><h3>What we would do</h3><p>Use the relationship to choose a short algebra question. Wait for direct evidence before awarding credit. This is a proposed tutoring rule drawn from the reviews. Its effect on learning would still need to be tested.</p></aside>
    <section class="compact"><h2>Three useful answers</h2><p>Scores are the individual means from two outside reviewers. The example below paraphrases the reports. Open a review link for the actual excerpt and its source check.</p>
    {"".join(rows)}</section>
    <section class="compact" id="base-rate"><div class="overline">Recreate a claim</div>
    <h2>When real links are rare</h2><p>Imagine 10,000 possible links between skills. Suppose a system finds 80% of the real links and also flags 20% of pairs that are unrelated. If very few pairs are related, false alarms can outnumber true hits.</p>
    <div class="simulator">
    <div class="case-label"><h3>How many pairs are really linked?</h3><output for="density" id="rate">2.14%</output></div>
    <div class="js-only"><input type="range" id="density" min="10" max="5000" step="1" value="214" aria-label="Percentage of pairs with a real link">
    <div class="presets"><button type="button" data-density="214">Report example · 2.14%</button><button type="button" data-density="5000">Balanced test · 50%</button></div>
    <details class="more-method"><summary>Change the assumed error rates</summary>
    <label class="rate-label" for="tpr">Percentage of real links found <output for="tpr" id="tpr-label">80%</output></label>
    <input type="range" id="tpr" min="1" max="100" step="1" value="80">
    <label class="rate-label" for="fpr">Percentage of unrelated pairs flagged <output for="fpr" id="fpr-label">20%</output></label>
    <input type="range" id="fpr" min="0" max="100" step="1" value="20"></details></div>
    <div class="prediction" id="prediction" aria-live="polite"><strong id="precision">8.04%</strong><p>of suggested links would be correct.</p></div>
    <div class="bar-split" aria-hidden="true"><span id="correct-fill" style="width:8.04%"></span></div>
    <div class="case-key"><span><i></i><b id="hit-count">171.2</b> true hits</span><span><i></i><b id="miss-count">1,957.2</b> false alarms</span></div>
    <p class="small" id="explain">Expected counts among 10,000 pairs. About 11.43 false alarms for each true hit.</p>
    <p id="calc" class="calc">171.2 ÷ (171.2 + 1,957.2) = 8.04%</p></div>
    <p><strong>Why the reviewers differed.</strong> At 2.14% prevalence, the arithmetic gives about 8% precision. The assumed 80% detection and 20% false alarm rates are illustrative. A single benchmark score does not establish both rates, and nothing here measures how many students would receive unearned credit.</p>
    <div class="two case-compare">
    <div class="lite"><h3>Mostly supported</h3><p>Opus credited the arithmetic but flagged an unstated assumption about transferring those error rates.</p>{cite("H01-R11")}</div>
    <div class="lite"><h3>Partially supported</h3><p>Astra gave more weight to how the report presented an assumed scenario as inevitable for a particular model.</p>{cite("O31-S1")}</div></div>
    </section>
    <section class="compact"><h2>One claim, two levels of access</h2>
    <p>OpenAI’s report also compared students who received a hint to use an analogy with students who did not. Opus inspected the full 1983 study and confirmed the quoted values. Neon reached only a bibliographic record and left the numbers unverified. Those verdicts can both be reasonable.</p>
    <div class="case-refs">{cite("H31-C2")}{cite("G01-C06")}</div>
    <p>The benchmark keeps both entries. It records what each reviewer could inspect separately from whether a claim was true.</p></section>
    <section class="block">{callout("Check the complete comparison","See every grade, caveat and sampled claim for the three knowledge graph reports.",topic("06"),"Open topic 06","book")}</section></div>''',"story")
