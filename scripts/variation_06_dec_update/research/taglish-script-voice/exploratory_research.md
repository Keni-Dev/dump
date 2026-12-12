# Natural Taglish scripts in Kenny’s voice

**Research synthesis · 7 November 2026**

The skill should draft for a named listener, check the language and delivery, then apply a voice profile grounded in Kenny’s own samples and corrections. For a first draft without samples, it can still write spoken Taglish and label the personal voice as uncalibrated.

## What the evidence supports

| Finding | What it means for the skill |
| --- | --- |
| **A switch can do a specific job.** Bautista describes switches that help speakers express a thought efficiently or change how formal or close a conversation feels. The examples come from particular speakers, settings, and earlier studies, including scripted radio. They illustrate possible functions. [Bautista, pp. 228–230](https://files.eric.ed.gov/fulltext/EJ720543.pdf) | Keep the term or phrase the intended listener and speaker would reach for. A switch may preserve a familiar technical term, soften a statement, or let a thought come out more easily. A line can stay in one language if that is how the thought flows. |
| **Mixed speech takes several forms.** CEnTaCS documents switches across clauses, words, and parts of words in Metro Manila recordings. Its spoken task was an elicited story retelling. TweetTaglish describes written social media. Each source captures a particular kind of language. [CEnTaCS corpus paper](https://biblio.ugent.be/publication/01M2Q84HJNZEB0D6FGJN876JCH) · [TweetTaglish](https://aclanthology.org/2022.lrec-1.225/) | Support English stems in Filipino constructions when idiomatic, as well as full-clause and phrase switches. Give the speaker and audience priority over a fixed English–Tagalog ratio or a model trained on captions and tweets. |
| **Particles affect meaning.** Fontillas reports that stance and honorific markers in conversations from three Tagalog varieties change function with context and audience. The dissertation record supplies the abstract and its reported results. Separate work analyzes how *daw* signals reported information. [Fontillas](https://animorepository.dlsu.edu.ph/etd_doctoral/423/) · [Tagalog reportative study](https://journals.linguisticsociety.org/proceedings/index.php/ExtendedAbs/article/view/595) | Treat particles as choices about meaning and relationship. *Daw* can indicate that a claim comes from someone else. *Po* can change how the line addresses the listener. Check both meaning and placement before keeping one. |
| **Natural to a listener and natural for the speaker are different judgments.** Yong and colleagues used both perspectives when bilingual annotators rated generated code-mixed text, including Tagalog. The study used written outputs from models available in 2023. [Yong et al., naturalness method and Fig. 6](https://aclanthology.org/2023.calcs-1.5.pdf) | Ask separately whether the wording fits the listener’s speech community and whether Kenny would say it. Let a human review the actual line and the recording. Model explanations of why it sounds natural supply no direct evidence of either. |
| **A spoken pass can expose friction.** NPR practitioner guidance recommends saying ideas aloud before drafting and reading the script back. UW’s manuscript guide recommends marking spoken phrases and important words where it helps delivery. These are production methods. [NPR via GPB](https://www.gpb.org/news/2023/02/17/need-write-toast-or-script-here-are-7-tips-let-your-voice-shine-through) · [University of Washington](https://csd.com.uw.edu/preparing-your-manuscript-for-the-ear/) | Draft in short thought groups. Give numbers and qualifiers room to land. Put breaks where Kenny would pause and keep performance cues sparse. Confirm timing by reading aloud at his pace when duration matters. |
| **Listening effects depend on the task.** In a Mandarin–English experiment, removing sound cues made some switched words harder to recognize. A separate Spanish–English experiment found better recall for some switched details. The language pairs and outcomes differ. [Shen et al.](https://doi.org/10.1017/S1366728919000877) · [Salig et al.](https://doi.org/10.3758/s13423-025-02823-1) | Check the actual reading with a relevant listener. A rule requiring a pause at every switch or using switches to make a fact memorable would go beyond this evidence. |
| **Examples and a written profile can help, with uneven results.** A study of written stories found that an author style sheet improved comparisons against its generic baseline. Work on everyday authors found persistent difficulty matching more informal written styles from a few demonstrations. A separate post-editing study found that participants’ sense of authenticity could diverge from machine-measured similarity. All three studied writing. [Ashok Kumar et al.](https://aclanthology.org/2025.ijcnlp-long.82/) · [Wang et al.](https://aclanthology.org/2025.findings-emnlp.532/) · [Baumler et al.](https://aclanthology.org/2026.acl-long.2030/) | Test a short, correctable profile with samples close to the intended audience. Judge the result with Kenny on a fresh topic. More examples or a higher similarity score alone give limited evidence about fit. |

## What the first skill version should do

1. **Take a brief.** Get the listener, main point, must-keep details, and any required length or format. Use the existing brief when it covers them. Ask one question only if the answer would materially change the script. The first pilot can use a plain spoken passage without a platform-specific opener or call to action.
2. **Draft from the idea.** Write the thought in the phrasing that fits the listener. Review the joins between languages, especially verbs with mixed forms and small words that change tone, certainty, or respect. Preserve concrete terms and intentional emphasis. Cut immediate bilingual restatements unless they help the listener understand.
3. **Use a small voice sheet.** Track Kenny’s phrasing, sentence rhythm, switching habits, humor, level of formality, and how he gets a point across. Attach a sample or explicit direction to each rule and identify the audience where it applies. If a habit appears once, keep it tentative. Copy the pattern and keep experiences and opinions tied to the current brief.
4. **Edit for speech and facts.** Break up lines that run out of breath or bury a date, condition, or exception. Keep useful fragments and reactions where they fit. Compare the final script to the brief. Mark or resolve missing details before putting a claim in Kenny’s mouth.
5. **Deliver the script first.** Keep delivery notes optional and short. If Kenny supplies a replacement line, ask him to confirm any proposed rule that would carry forward to future scripts. A correction for one audience can stay specific to that audience.

### Illustrative edit

In this fictional brief, sign-in worked in a test. The team still needs to try account recovery on an actual phone.

> “Regarding our sign-in functionality, successful na po yung testing. Moving forward, i-te-test na rin ang account recovery on an actual phone.”

> “Gumana yung sign-in sa test. Next, kailangan pa nating i-try yung account recovery sa actual phone.”

The edit puts the result and the outstanding check in separate spoken lines. It keeps the terms people are likely to recognize in this example and preserves the status of the phone test. The intended relationship is casual, so the rewrite drops *po*. Both lines are invented examples for inspection. Kenny’s phrasing for this situation is still open.

## What is specific to Kenny now

Kenny asked for scripts that sound natural and carry his personality. He selected a format-neutral first test. Those are confirmed design choices. His preferred vocabulary, register, pacing, use of humor, and switching patterns in speech are still open. Start with a short, unscripted voice note or close transcript. Use a second sample on a fresh topic when possible so the same recording does not serve both as the example and the test.

The first comparison should use the same brief for both drafts. Give one draft the personal profile and keep the same Taglish and spoken-writing guidance for both. Review ease of delivery, naturalness, clarity, factual accuracy, and whether Kenny would say the lines. Kenny’s own line edits provide the most direct next input. The procedure is in the [first voice test plan](voice_test_plan.md).

## Research record

This bounded desk review used the [R&D index](../../master-prompts/research-development/00_INDEX.md), with exploratory evidence gathering, a proposed validation design, and a decision about what is ready to prototype. The source window allowed foundational studies and directly relevant work through 7 November 2026. Sources were chosen for relevance and inspectability. The full CEnTaCS text did not load in the synthesis pass, so the finding above uses the authors’ Ghent University abstract. The item reports record their own inspected passages, queries, and access limits.

The synthesis search used the web queries below and followed links to the university, conference, and practitioner records. It stopped once each proposed skill component had supporting evidence and an explicit limit.

- `Maria Lourdes Bautista 2004 Tagalog English code switching mode of discourse pdf proficiency driven Taglish switch functions DLSU`
- `Tagalog English code switching spontaneous spoken corpus Philippines SEAME Taglish podcast transcription CEnTaCS Magbanua De Leon discourse particles Dita`
- `NPR training writing for the ear script radio read aloud write like you talk Stanford oral script`
- `LLM personal writing style personalization few shot writing user voice held out human study author style prompting personal writing examples LaMP`

### Item reports

- [Natural Taglish](results/Natural_Taglish.json)
- [Spoken Script Craft](results/Spoken_Script_Craft.json)
- [Personal Voice Calibration](results/Personal_Voice_Calibration.json)

All three reports passed the research skill’s 10-field check. A separate check matched the files to the outline and verified the uncertainty markers, claim-to-source references, and local links. The reports contain 15 findings across 23 source records. Kenny’s voice test is still pending.

Proceed to a prototype with the general language and delivery workflow. Keep the voice sheet provisional until Kenny approves examples and judges a draft on a fresh brief. A format-neutral test leaves audience-specific delivery choices open for later work.
