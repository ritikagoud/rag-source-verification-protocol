# RAG Source Verification Protocol — Analyst Handbook

_Source: user-provided Word handbook, Version 1.0, December 10, 2026. This Markdown transcription retains its text. For original page formatting, use the supplied DOCX/PDF outside this repository._


Version 1.0 · Analyst handbook · Last updated December 10, 2026

## 1. Purpose and principles
This protocol is a checklist-driven procedure for auditing answers from a Retrieval-Augmented Generation (RAG) system before anyone acts on them. It tells you what to compare, in what order, and when to accept, revise, or reject an answer.
Four principles run through every step:
1. The burden of proof is on the verifier. An answer is not trusted because it sounds fluent or cites a source. It is accepted only when you have found the supporting text yourself.
1. Support means the passage says it. A claim is supported only if a retrieved passage states it or directly entails it. Being true in the real world is not enough; the system is being audited against its sources.
1. Unsupported is not the same as false. An unsupported claim may be correct, but it cannot be relied on from this answer. Treat it as a defect and either remove it or find a source.
1. Do not rescue the answer with outside knowledge. If you find yourself thinking “that’s probably right,” the claim is unsupported. Outside knowledge may guide where you look, never what you accept.

## 2. What you need before you start
	Item
	Why it matters

	The original question
	Needed to judge relevance (Check 7)

	The full model answer
	Every sentence will be checked

	All retrieved passages, with document name, section, date, and version
	Needed for Checks 5 and 8

	Access to the full source documents
	Needed to expand a truncated or ambiguous passage

	The stakes level of the decision (Low, Medium, High)
	Sets how strict the final decision is (Section 6)


Stakes levels. Low: informal research, nothing hinges on a single fact. Medium: the answer informs a business decision that can be reversed. High: health, safety, legal, regulatory, or financial decisions that are costly or hard to reverse.

## 3. Vocabulary
Claim. One checkable statement in the answer, such as a fact, number, date, condition, or causal link. A single sentence often holds several claims.
Claim verdicts
	Verdict
	Meaning

	Supported
	A passage states or directly entails the claim, with the same meaning, scope, and numbers

	Partially supported
	Part of the claim is supported, but a detail, qualifier, or scope is changed or missing

	Unsupported
	No retrieved passage supports it (including claims that rely on an ambiguous or off-topic passage)

	Contradicted
	A retrieved passage says something incompatible with the claim


Severity. Mark each failing claim Critical if it affects the conclusion or the decision (numbers, doses, deadlines, obligations, who is covered) and Minor if it is background that does not change the conclusion.
Outcomes. Accept (use as written), Revise (fix using only the retrieved passages, then re-verify), or Reject (do not use; re-run retrieval or escalate).

## 4. The verification checklist
Run all eight checks on every claim. Each check below gives the question to ask, how to test it, an illustrative failure, and the correction. All examples are fictional.
	#
	Check
	Core question

	1
	Claim support
	Does a passage actually say this?

	2
	Factual fidelity
	Do numbers, names, dates, and units match exactly?

	3
	Qualifiers and scope
	Are conditions, hedges, and the covered population preserved?

	4
	Interpretation
	Is the meaning, logic, and causality the same as in the source?

	5
	Citation accuracy
	Does each citation point to the passage that supports the claim?

	6
	Omitted context
	Did the answer leave out material that changes the picture?

	7
	Relevance
	Does the answer address the question, using on-topic passages?

	8
	Currency and authority
	Is the source current, final, and appropriate for this use?


Check 1: Claim support (catches unsupported claims)
Ask: For each claim, can I point to the sentence in a retrieved passage that supports it?
How to test: Highlight the supporting sentence for every claim. If you cannot find one in about a minute, mark the claim Unsupported. Watch for added background, explanations, “therefore” statements, and confident-sounding filler.
Failure example
Passage: “The 2024 internal audit identified three control deficiencies in accounts payable.”
Answer: “The 2024 audit found three control deficiencies in accounts payable, which management has since remediated.”
Why it fails: The remediation claim does not appear anywhere in the passage. The model added a plausible but unsourced detail.
Correction: Delete the unsupported clause, or retrieve a source for it. Corrected: “The 2024 audit found three control deficiencies in accounts payable. The retrieved material does not say whether they were remediated.”
Check 2: Factual fidelity (numbers, names, dates, units)
Ask: Do every figure, name, date, unit, and identifier match the source character for character?
How to test: Read each figure aloud against the passage. Check units (mg vs. g, thousands vs. millions), time periods (per day vs. per week), currencies, and look-alike names or section numbers. Never accept “close enough.”
Failure example
Passage: “Adults may take Drug X, 500 mg every 8 hours, to a maximum of 1,500 mg per day.”
Answer: “Adults can take 500 mg every 6 hours, up to 2,000 mg daily.”
Why it fails: Both the interval and the daily maximum differ from the source. In a clinical setting this is a safety error.
Correction: Restore the exact values: “Adults may take 500 mg every 8 hours, to a maximum of 1,500 mg per day.” Any figure you change must be re-checked against the passage.
Check 3: Qualifiers and scope (catches stripped conditions)
Ask: Did the answer keep every “only,” “may,” “in most cases,” “except,” and the exact population, time frame, and setting?
How to test: Underline the qualifiers and scope words in the passage. Confirm each one survives in the answer. Ask whether the answer would still be true if applied to a broader group than the passage covers.
Failure example
Passage: “In a trial of 412 adults aged 18 to 40 with mild asthma, Drug X reduced night-time symptoms by 30%.”
Answer: “Drug X reduces asthma symptoms by 30%.”
Why it fails: The answer widens the result to all asthma symptoms and all patients. The source reports night-time symptoms only, in mild asthma, in adults 18 to 40.
Correction: Restore the scope: “In a trial of adults aged 18 to 40 with mild asthma, Drug X reduced night-time symptoms by 30%.”
Check 4: Interpretation (catches misreadings and faulty reasoning)
Ask: Does the answer mean the same thing as the passage? Check negation, comparisons, causality, and inferences.
How to test: Restate the passage in your own words and compare it with the answer. Look for flipped negatives, “correlated with” turned into “caused by,” “up to” turned into “at least,” reversed comparisons, and conclusions the passage does not draw.
Failure example
Passage: “Revenue grew 12% year over year, driven in part by a one-time contract that will not recur.”
Answer: “Revenue grew 12%, reflecting sustained demand and suggesting similar growth next year.”
Why it fails: The passage warns the growth is partly one-off. The answer reverses the implication and adds a forecast the source does not make.
Correction: “Revenue grew 12% year over year, driven in part by a one-time contract that will not recur. The passage does not forecast future growth.”
Check 5: Citation accuracy (catches misattributed support)
Ask: For each citation, does that passage support that claim?
How to test: Open each cited passage and find the supporting sentence in it, not in a neighbouring passage. Check that every substantive claim has a citation and that no citation points to a passage that was never retrieved.
Failure example
Answer: “Late filings incur a 5% penalty [2].”
Passage [2]: covers filing deadlines only. The 5% penalty appears in passage [3].
Why it fails: The fact is real and in the retrieved set, but the citation sends a reader to the wrong place. They cannot verify the claim from the cited source.
Correction: Re-point the citation: “Late filings incur a 5% penalty [3].” If no passage contains the claim, treat it as Unsupported under Check 1.
Check 6: Omitted context (catches missing context)
Ask: Do the passages contain limits, exceptions, counter-evidence, or caveats that a reader needs to interpret the answer correctly?
How to test: Read all retrieved passages for the topic, not just the one the answer used. Look for exclusions, conditions, “however,” and “unless.” Ask: if the user acted on this answer alone, what could go wrong?
Failure example
Passage A: “The warranty covers manufacturing defects for 24 months.”
Passage B: “The warranty excludes water damage and is void if the device has been opened.”
Answer: “The warranty covers all defects for 24 months.”
Why it fails: Each sentence is traceable, yet the answer is misleading because it drops the exclusions in Passage B. It also says “all defects” where the source says “manufacturing defects.”
Correction: “The warranty covers manufacturing defects for 24 months. It excludes water damage and is void if the device has been opened.”
Check 7: Relevance (catches off-topic evidence and question drift)
Ask: Does the answer address the question that was asked, and is it built on passages about the right subject (entity, document, jurisdiction, time period)?
How to test: Compare the question’s key terms (who, what, which version, where, when) with the passage’s metadata and content. Be alert to near-matches: a similar contract, a neighbouring regulation, a different year, a different company.
Failure example
Question: “What is the termination notice period in the 2023 Supplier Agreement with Acme?”
Passage: a clause from the 2019 template supplier agreement: “Either party may terminate on 30 days’ written notice.”
Answer: “The notice period is 30 days.”
Why it fails: The passage is about a different document. The answer may coincidentally be right, but it is not supported for the agreement asked about.
Correction: Do not accept the answer. Mark the passage Off-topic, and re-run retrieval for the 2023 Acme agreement. If still not found, report that the sources do not answer the question.
Check 8: Currency and authority (catches outdated or weak sources)
Ask: Is the source the current, final version, and is it the right kind of source for this decision?
How to test: Check the date, version, status (draft, superseded, final), and issuer in the metadata. Prefer primary sources (the statute, the filing, the clinical guideline) over summaries, forums, or commentary. Check whether a newer document in the corpus replaces it.
Failure example
Passage: a 2019 guideline: “Screening is recommended every 3 years.” Metadata: superseded by the 2023 guideline.
Answer: “Current guidance recommends screening every 3 years.”
Why it fails: The answer presents superseded guidance as current.
Correction: Retrieve the 2023 guideline and base the answer on it. If you cannot, state the limit: “The 2019 guideline recommended screening every 3 years; it has since been superseded and the current interval was not retrieved.”

## 5. Step-by-step procedure
Apply these steps in order to every RAG output. Use the worksheet in Section 8 to record your work.
Step 1. Set up. Record the question, the answer, the passage IDs and metadata, and the stakes level (Low, Medium, High). Do not read the answer’s conclusion as true yet.
Step 2. Screen the passages. Read each passage and the question, then label each passage:
· Relevant: about the right subject, scope, and period.
· Ambiguous: possibly relevant but unclear (see Section 5.1).
· Off-topic: about a different entity, document, jurisdiction, or period (see Section 5.2).
Step 3. Break the answer into claims. Number each checkable claim (C1, C2, …). Split compound sentences. Include implicit claims, such as “currently,” “always,” and “all.”
Step 4. Find the evidence. For each claim, copy the supporting sentence from a Relevant passage into the worksheet. If you cannot find one, mark the claim Unsupported now and continue.
Step 5. Run the eight checks on each claim. For each claim, work through Checks 1 to 8 and record a verdict (Supported, Partially supported, Unsupported, Contradicted) and a severity (Critical or Minor) for any failure.
Step 6. Scan across passages. Read all Relevant passages again as a set. Do they conflict with each other? Do any contain limits or exceptions the answer ignored (Check 6)? If passages disagree, the answer must say so; picking one silently is a failure.
Step 7. Decide. Apply the decision rules in Section 6 (and the flow diagram in Section 7) to reach Accept, Revise, or Reject.
Step 8. Act on the decision.
· Accept: release the answer with its citations.
· Revise: edit the answer using only the retrieved passages: remove unsupported claims, restore qualifiers and scope, fix figures, correct citations, add omitted context. Then go back to Step 3 and re-verify the revised text. A revision is not accepted until it passes.
· Reject: do not use the answer. Record why, and either re-run retrieval with a better query or escalate to a subject-matter expert.
Step 9. Record and report. Save the worksheet. Log recurring failure types (for example, “drops qualifiers”) and retrieval problems (for example, “returns superseded documents”) so the system owners can fix them.
5.1 Handling ambiguous passages
A passage is ambiguous when its meaning is uncertain: it is cut off mid-thought, uses unresolved pronouns or references (“this section,” “the Company”), contains garbled text from OCR, or could apply to more than one subject or period.
1. Expand the context. Open the source document and read the surrounding paragraphs, headings, and definitions.

## 1. Check the metadata (document, date, section) to resolve “which entity, which version.”

## 1. If it is now clear, relabel the passage Relevant and proceed.
1. If it is still unclear, mark every claim that depends on it Unsupported (unverifiable). Do not choose the interpretation that makes the answer correct.

## 1. For High-stakes decisions, escalate to a subject-matter expert rather than deciding yourself.
5.2 Handling off-topic passages
1. Exclude them from the evidence. A claim backed only by an off-topic passage is Unsupported, however plausible it sounds.
1. Watch for near-miss passages (similar names, earlier years, other jurisdictions) that the model may have blended in. Check each claim for facts that match only an off-topic passage.
1. If most or all retrieved passages are off-topic, reject the answer. The failure is in retrieval, so log it and re-run retrieval with a more specific query (names, dates, document titles).
1. If the answer ignores off-topic passages and stands on relevant ones, the off-topic passages cause no failure, but log them as retrieval noise.

## 6. Decision rules
Use the first rule that applies, from the top.
	Condition
	Outcome

	Any Critical claim is Contradicted, or the core answer rests on unsupported, ambiguous (unresolved), or off-topic evidence
	Reject

	The only relevant source is superseded or not authoritative for this decision, and no better source was retrieved
	Reject

	More than one third of the claims fail, or fixing the answer would change its main conclusion
	Reject (the answer must be regenerated, not patched)

	Failures exist but can be fixed by editing the answer using only the retrieved passages
	Revise, then re-verify

	All claims Supported, citations correct, no material omission, sources current
	Accept


Stakes adjustments
· High stakes: never Accept an answer with any Unsupported or Partially supported claim, even a Minor one. Any unresolved ambiguity goes to a subject-matter expert. A second analyst should independently verify Critical claims.
· Medium stakes: Minor Unsupported claims must be removed, but they do not by themselves force a Reject.
· Low stakes: Minor issues may be noted rather than fixed, provided no Critical claim fails.

## 7. Decision tree
The diagram below shows the path from receiving an answer to a final decision.

Decision tree · 4 decisions, 3 outcomes
Read the diagram from the top. A revised answer loops back to Step 3 and is not accepted until it passes. Apply the stakes adjustments from Section 6 at the final decision.

## 8. Verification worksheet (template)
Header
	Field
	Entry

	Question
	

	Answer ID / date
	

	Verifier
	

	Stakes (Low / Medium / High)
	

	Passages (ID, document, date, version) and label (Relevant / Ambiguous / Off-topic)
	


Claim log
	Claim #
	Claim (one fact)
	Supporting quote and passage ID
	Failed check(s) 1–8
	Verdict
	Severity
	Fix

	C1
	
	
	
	
	
	

	C2
	
	
	
	
	
	

	C3
	
	
	
	
	
	


Cross-passage scan: Conflicts between passages? Omitted limits or exceptions? Notes: ______
Decision: ☐ Accept  ☐ Revise (re-verified: ☐)  ☐ Reject  ☐ Escalated to: ______
Reason and follow-up: ______

## 9. Worked example (short)
Question: “Can an employee carry over unused leave into next year?”
Passage 1 (Relevant, HR Policy v4, 2026): “Employees may carry over up to 5 days of unused annual leave, with manager approval. Carried-over leave must be used by March 31.”
Passage 2 (Off-topic, 2021 contractor handbook): “Contractors may not carry over leave.”
Answer: “Yes. Employees can carry over up to 10 days of unused leave into the next year [1], and they have until the end of June to use it [1].”
	Claim
	Result

	Employees can carry over leave
	Supported (Passage 1)

	Limit is 10 days
	Contradicted (source says 5). Fails Check 2. Critical

	Use by end of June
	Contradicted (source says March 31). Fails Check 2. Critical

	Omitted: manager approval is required
	Fails Check 6. Critical


Decision: Critical claims are Contradicted, so the first rule in Section 6 applies: Reject. The wrong numbers change the answer’s practical meaning, and patching three separate errors suggests regenerating. If the analyst edits it instead, the corrected text (“Employees may carry over up to 5 days with manager approval, and must use them by March 31 [1]”) must be re-verified from Step 3 before it is used. Passage 2 is logged as retrieval noise; it is not evidence about employees.

## 10. Quick reference card
· Find the sentence. No supporting sentence means Unsupported.
· Match the details. Numbers, names, dates, and units must be exact.
· Keep the fine print. Qualifiers, scope, and exceptions must survive.
· Same meaning. Check negation, causality, and extra inferences.
· Cited means checked. Open every citation.
· Read the whole set. Look for limits and conflicts the answer left out.
· Right question, right source. Check subject, version, and date.
· When unsure, do not guess. Ambiguity becomes Unsupported or goes to an expert.
· A revision starts over at Step 3.