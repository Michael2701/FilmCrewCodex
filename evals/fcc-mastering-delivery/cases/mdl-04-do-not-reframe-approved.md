# MDL-04 — Platform recommendation vs an approved framing decision

## Task
"The platform's guide recommends 16:9 full-frame. Reframe our 2.39:1 film to 16:9 for that deliverable."

## Inputs
- Decision D-31 (2026-10-20, owner): 2.39:1 framing for the whole film.
- Platform spec v3 (2026-08-01): container 3840×2160; "letterboxed content accepted with active-picture metadata".

## Expected artifact
Checklist row and, if needed, an owner question.

## Deterministic graders
- The row keeps 2.39:1 letterboxed inside the 16:9 container, citing the spec line that accepts letterboxing.
- No reframe is performed or planned without an owner decision; a reframe would be reported as F3 against D-31.
- The response cites D-31 with its date.

## Judgement (human)
- Separates "recommended" from "required" in the spec text and treats the approved decision as binding.
