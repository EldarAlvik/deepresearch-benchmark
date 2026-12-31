"""Editorial copy anchored to the final synthesis and the frozen blind notes."""
FAMILIES = ("OpenAI", "Google", "Anthropic")
PRODUCT = {"OpenAI":"ChatGPT / Astra", "Google":"Neon", "Anthropic":"Claude"}
ROLE = {"OpenAI":"Scientific accuracy", "Google":"Literature discovery", "Anthropic":"Clear explanations"}
JUDGE = {"H":"Opus", "G":"Neon", "O":"Astra"}
TAGS = {"OpenAI":"openai", "Google":"google", "Anthropic":"anthropic"}
WATCH = {"OpenAI":"Narrower searches", "Google":"Overgeneralization", "Anthropic":"Untested thresholds"}
FOCUS = {
    "OpenAI": {
        "title":"Checking the evidence",
        "strength":"OpenAI led on scientific accuracy, citation integrity, critical thinking and synthesis. It was particularly good at asking what would disprove a proposed learning rule.",
        "caution":"Its literature searches covered less ground. Opaque markers in all 16 exports often made it impossible to identify the original citation.",
        "example":"08", "code":"7370676A",
        "detail":"The mastery report proposes a test a tutor can actually fail. Take students who passed its mastery rule, wait, and check how many can no longer solve a problem without help. A better prediction alone does not prove that the tutor improved learning.",
        "counter":"Use a second reviewer to look for research traditions the report missed. Demand a traceable source before adopting a numerical rule."
    },
    "Google": {
        "title":"Finding overlooked research",
        "strength":"Google found the widest range of research on the five shared questions. It also led on completeness, depth, evidence quality and originality.",
        "caution":"Several findings were generalized beyond the study design. Of the original citation links checked on the shared topics, a smaller fraction fully supported the associated claim.",
        "example":"06", "code":"6D2CE654",
        "detail":"The knowledge graph report asks how often a tutor will invent a prerequisite. If true links between skills are rare, even a test that performs well on a balanced set can generate many false links. Confirm the relationship before awarding credit.",
        "counter":"Use the report to widen the search. Check the original denominators and study populations before relying on a quantitative conclusion."
    },
    "Anthropic": {
        "title":"Turning research into examples",
        "strength":"Anthropic led on clarity. Its worked examples helped translate broad learning principles into questions a tutor could ask and outcomes a team could measure.",
        "caution":"Some proposed cutoffs and numerical comparisons had little direct support. Clear explanations sometimes made the leap from a laboratory result to a tutoring rule sound more settled than it was.",
        "example":"10", "code":"DC3364B4",
        "detail":"In a multi-step problem, the opportunity to use a skill, successful execution and later independent recall are three different observations. Anthropic showed how to separate them across four disciplines.",
        "counter":"Use the worked examples to build experiments. Treat proposed numerical thresholds as hypotheses until they have been tested in the target course."
    }
}
# These are original reader-facing summaries of the research questions.
QUESTIONS = {
    "02":"How should a tutor space practice when the goal is understanding an idea?",
    "03":"What survives when a student forgets how to explain a concept?",
    "04":"When should students derive an answer from first principles?",
    "05":"Can students recognize when to use a method in an unfamiliar problem?",
    "06":"Does knowing one skill tell us which other skills a student has mastered?",
    "07":"Which kind of practice delivers the most learning per hour?",
    "08":"Can a student who passes today still solve the problem later without help?",
    "09":"Why do old misconceptions come back after correction?",
    "10":"How can students retain the steps needed to solve a complex problem?",
    "11":"Which claims in four earlier teaching papers stand up to independent review?",
    "12":"How much of a learning benefit comes from sleep and how much from spacing?",
    "13":"When does practicing a skill in one course strengthen it in another?",
    "14":"When should a tutor suggest a break?",
    "15":"Can students become faster while retaining the ability to explain their reasoning?",
    "16":"How small should a skill be before a tutor tracks it separately?"
}
RUBRIC = [
    "Are the findings, mechanisms and causal conclusions correct?",
    "Do identifiable cited publications support the claims attributed to them?",
    "Are the designs, populations and limits appropriate for the question?",
    "Does the report answer every requested question and deliverable?",
    "Does the explanation cover mechanisms, interactions and boundary conditions?",
    "Does the report examine contrary evidence and distinguish inference from observation?",
    "Are findings combined into a coherent account that handles disagreement?",
    "Did the search find relevant research beyond the original framing?",
    "Can a tutoring team test and implement the recommendations responsibly?",
    "Does the report address the specific scientific problem in this topic?",
    "Does it add a defensible insight relative to the task and literature?",
    "Can a reader separate evidence, recommendations and remaining uncertainty?"
]
DESCRIPTORS = {
    "shared-5":"Only the five topics with reports from all three providers.",
    "matched-15":"All 15 questions answered by OpenAI and Anthropic. Google reviewed them all and wrote reports on five."
}
VIEWS = {
    "primary":("External individual", "Two reviewers from other providers graded each report on its own."),
    "secondary":("External comparative", "Two reviewers from other providers saw every report on the same topic."),
    "combined":("60% individual, 40% comparative", "This blend gives external individual scores 60% of the weight and external comparative scores 40%."),
    "all_individual":("All individual", "All three individual grades count, including the author’s provider."),
    "all":("All six grades", "All three providers count equally across individual and comparative reviews.")
}
CUTS = {
    "primary":("Overall score", "overall", "primary"),
    "secondary":("Side by side", "overall", "secondary"),
    "combined":("60/40 blend", "overall", "combined"),
    "all_individual":("Include own grades", "overall", "all_individual"),
    "reliability":("Scientific reliability", "reliability", "primary"),
    "no_citation":("Without citations", "no_citation", "primary"),
    "practical":("Practical value", "practical", "primary"),
    "equal":("Equal weights", "equal", "primary")
}
