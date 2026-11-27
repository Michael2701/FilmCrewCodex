# Rights, clearance and AI-use disclosure

**Contents:** 1 Stance: questions, not advice · 2 Clearance inventory · 3 Writing a rights question · 4 Instruments to
check before release · 5 Disclosure plan per territory · 6 Checks

## 1. Stance: questions, not advice
FilmCrewCodex is not a legal adviser. Production counsel secures rights, assembles the chain of title and decides risk
tolerance; the clearance coordinator flags conservatively and recommends workarounds; counsel decides
`[VP; S-PR1-27, S-PR1-28]` `[VP-s; S-PR1-29]`. Law on AI-generated material (authorship, training data, likeness) is
unsettled `[OQ; 02A C6.1]`. So this skill: finds the item, states the facts, names what is blocked and the options,
and routes the question to the human with legal responsibility (via the owner). It never writes "this is allowed",
"fair use applies" or "no clearance needed" `[AR; 06 §4 derived req. 5]`.

## 2. Clearance inventory (from breakdown, references, specs and the cut)
| Category | What to look for in AI-native work `[AI]` |
|---|---|
| Real people | likeness, voice, name; look/sound-alikes; crowd built from real photos (consent reference) |
| Names and numbers | real names, phone numbers, addresses, plates in script or generated text |
| Brands, logos, insignia | generated signage and packaging; generated text in frame (generators invent near-real marks) |
| Artwork and architecture | recognisable works in generated set dressing; style imitation of a living artist |
| Music | generated music resembling a known work; licences limited in media or term (a classic mistake `[VP; S-PR1-27]`) |
| Footage and stills | archive clips, reference photos used as inputs (input licence status) |
| Third-party IP resemblance | output resembling a known character, design or franchise needs legal review `[VP; S-GAP-17]` |
| Inputs and tools | licence of every reference, model terms of the tool used (as a question, with the tool's opaque name) |
| Training/conditioning | material of talent or crew used to train or condition a model — not without clearance `[VP; S-GAP-17]` |
Text and image scanning for brands, names and logos in generated frames is a high-fit task for an agent; look-alike
judgement and the legal call are not `[AR; 02A C6.2]`.

## 3. Writing a rights question (`assets/templates/rights-question.md`)
Facts only: item, where it appears (unit, timecode, frame), how it was made (provenance record id), the input and its
licence status, the intended use and release scope, what is blocked meanwhile, options (replace, alter, clear, cut) with
production cost (from fcc-producing). No opinion on legality. Record it in production state `open_questions` with
`needs: owner/legal`.

## 4. Instruments to check before release (do not quote provisions from memory)
The single maintained, dated copy of the legal, labour and ethics status is **`research/06_AI_NATIVE_FILMMAKING.md` §4**
(status as of 2026-11-24, marked VOLATILE). Categories it tracks, which the legal human must re-verify for the release:
performer guild terms (digital replicas, synthetic performers, minors, security); writer guild terms (AI not a writer,
disclosure, training notice); director guild terms (consultation, GAI not a person, footage incl. GAI); awards
eligibility rules (human authorship, consent for acting, AI-use disclosure requests); AI-content transparency law per
territory (machine-readable marking by providers, deep-fake disclosure by deployers with an artistic-work carve-out on
*how*, not *whether* `[VP; S-AN-58]`); codes of practice on marking and labelling; copyright-office guidance on human
authorship; voice and likeness rights statutes and bills; distributor/studio GenAI policies. If the installed skill
cannot reach the research package, ask the legal human for the current status — do not substitute recollection.

## 5. Disclosure plan per territory (`assets/templates/disclosure-plan.md`)
Rows: territory × instrument × what must be disclosed (machine-readable marking, on-screen or credit notice, metadata,
notice to a guild or awards body) × where it lives (manifest, credits, metadata sidecar, press kit) × verified by
(legal human) × verification date × source. Pre-fill the rows from the release plan and the §4 table; leave the
"required?" column for the legal human. The plan is reserved: the owner (with legal) approves it; release is blocked
until every row has a dated verification after the last change to the cut. Internal provenance (records) feeds the
external disclosure; the C2PA `digitalSourceType` and `c2pa.ai-disclosure` fields can carry the machine-readable part
`[VP; S-GAP-25]` `[AR]`.

## 6. Checks
- `PVC-D7` (D): every input and output item in the clearance inventory has a licence status; `unknown` blocks.
- `PVC-J3` (J/D): disclosure plan rows for every release territory, each with a verification date later than the last
  cut change and the name of the verifying role.
