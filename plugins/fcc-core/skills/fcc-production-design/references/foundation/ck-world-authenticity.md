---
id: ck-world-authenticity
title: World — historical and cultural authenticity
version: 0.1.0
concepts: [CK-40]
---
# World — historical and cultural authenticity

**Contents:** CK-40 Historical and cultural authenticity

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

FilmCrewCodex supplies the *method*: canon, references, period research, consultation and documented departures. The
period, place and look of a given work are project canon and never library values `[P1:15 §8]`. Downstream: CK-08,
CK-31, CK-33.

## CK-40 Historical and cultural authenticity
- **Principle.** Fidelity of the story world to a period or culture: objects, architecture, costume, language,
  behaviour, gesture, social relations, light and sound. In invented worlds, it means internal consistency with the
  cultures the world draws on. Practice: research period sources. Engage historical advisers and cultural consultants
  from the depicted community *early*, at story stage and not only for set dressing. Document deliberate departures
  `[AP; PK; S-CK-38]`.
- **Documented practice.**
  - *Barry Lyndon*: period illumination and paintings were researched, real period houses used, and candlelight shot
    as candlelight `[VP; S-CK-29]`. The cinematographer still *interpreted*, lighting more from the side than the
    paintings did. Authenticity is a creative judgment, not reproduction `[VP; S-CK-29]`.
  - Institutional cultural review: the Oceanic Story Trust (later Oceanic Cultural Trust) reviewed script drafts,
    names and designs for *Moana* and *Moana 2*. These accounts are mainly self-reported, and critics question how deep
    such processes go `[VP-s; S-CK-38]`.
  - Acting styles and performance codes are culturally and historically specific `[VP; S-CK-28]`.
- **Purpose.** It creates belief and specificity. Errors pull knowledgeable viewers out of the film. Misrepresentation
  harms communities and the work's credibility `[PK]`.
- **Applies when.** Any work set in a real period or culture, or in a world modelled on one. It weighs most where
  errors are likeliest and most visible: cultures under-represented in training data `[AI]`, close-ups, and text.
- **Consequences.** Followed: a specific, credible world, and depicted communities treated with respect. Violated:
  anachronisms and stereotypes. Knowledgeable viewers stop believing, and the work can do real harm.
- **Legitimate exceptions.** Deliberate anachronism for theme (modern music in a period film) or stylisation. Such
  choices are made *knowingly* and stated in the project's canon `[PK]`.
- **Intentional departure.** A canon entry naming the departure, its scope (music only, costume only, the whole
  world) and its reason. Still required: everything outside the declared scope stays faithful. A stylisation does not
  license stereotypes of a real community.
- **Violation signatures.**
  - Furniture and set dimensions not checked against real or period references, which then breaks the blocking that
    depends on them `[P1:15 RM-PD1]`. Sets that look new where period and use call for wear; age and wear are an
    explicit design parameter `[P1:15 RM-PD6]`. Script, canon and rules disagree about the world (wall finish, number
    of fixtures, a prohibited effect), and no script-to-canon diff runs before breakdown `[P1:15 RQ-31]`.
  - **[AI]** Training-data priors yield modern objects in period scenes (zips, plastics, signage typography, power
    lines); homogenised "generic historical" costume; wrong-script or garbled text; stereotypes for under-represented
    cultures; gestures, proxemics and etiquette from the dominant culture (CK-33); and mixed-up regional architecture.
  - **[AI]** Machine-written dialogue uses modern idiom in period settings.
- **Checks.**
  - `CK-40.D1` Canon fields (period, location, culture, language) are attached to every shot record, and a
    script-to-canon diff has been run `[P1:15 RQ-31]`.
  - `CK-40.D2` Set and prop dimensions and finishes are referenced to cited real-world or period sources, and
    assumptions are listed for confirmation `[P1:15 RM-PD1, RM-PD5]`.
  - `CK-40.M1` Object, text and script detection against a period or culture allow-list and deny-list.
  - `CK-40.J1` Authenticity and representation, judged by domain experts (historian, cultural consultant from the
    depicted community, dialect coach). **AI cannot certify cultural authenticity** `[AR]`. A model reviewer may
    raise `CK-40.M1` findings and questions. It may not sign off `CK-40.J1`.
- **Evidence.** P (thinly sourced). S-CK-28, S-CK-29, S-CK-38; production `[P1:15 RM-PD1, RM-PD5, RM-PD6, RQ-31]`.
  - Gap: `[OQ]` no inspected professional guideline (guild, BFI or similar) on cultural consultation; cultural
    practice sources are thin and PR-heavy (05 §2, §9).
