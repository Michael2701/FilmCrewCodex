# Rewriting, production adaptation, revision marking, authorship

**Contents:** Modes and authority · Rewriting against consolidated notes · Preserving voice · Production adaptation of
locked text · Meaning-change test · Revision proposals · Revision marking · Authorship, guild and eligibility flags ·
Checks

## Modes and authority
| Mode | Text status | What the skill may do | Who accepts |
|---|---|---|---|
| draft | none yet; owner brief assigns writing to the skill | write pages from an approved brief/outline | owner (and writer of record, if any) |
| rewrite | draft (unlocked) | revise against the consolidated note set; propose structural changes back to story-development | writer of record / owner |
| adaptation | approved or locked | proposals only (`revision-proposal.yaml`); never edit the file | owner / writer (reserved) |

Approved screenplay and dialogue are rank 3; changes are reserved owner decisions (fcc-authority). Projects often
assign screenplay creation to an external human author; the skill stays useful there for adaptation and proposals.

## Rewriting against consolidated notes
1. Work only from the consolidated set (raw notes contradict each other) `[VP; S-PR1-21:SE]`.
2. For each note: restate the diagnosis in one line; decide whether the suggested fix serves it or another fix serves
   it better; the writer of record's intent wins over a suggestion `[PK]`.
3. Smallest change that answers the diagnosis; leave unaffected lines untouched; report exactly what changed
   `[P1:15 RQ-15]`.
4. Check each change against `keep`, the voice profile, the bible (no new story fact without a delta) and the scene
   function (the turn still happens).
5. List notes not addressed, with the reason (conflicts with another note, needs a story decision, declined by the
   writer).
Listed mistakes in the trade: ignoring notes, over-complying with them, unfilmable description, over-length
`[PK; 02A C1.5]`.

## Preserving voice
- A rewrite in someone else's voice is a new author's draft, not a revision. Imitate the writer's diction and rhythm,
  using their own lines as samples (voice profile).
- Prefer cutting and re-ordering the writer's words to writing new ones.
- Never "upgrade" style (more lyrical description, wittier lines) unless a note asks for it.
- Flag `voice_risk` on every proposal: low (format, presence), medium (a reworded direction), high (new dialogue).

## Production adaptation of locked text
Goal: make the intent shootable and unambiguous for the departments without changing meaning. Walk the scene for:
- **Unfilmables** that carry a beat ("for the first time", "she realises") → flag, and propose a visible correlate that
  keeps the meaning, or leave the text and give fcc-directing/fcc-performance an interpretation note.
- **Presence** ambiguities: who is in the room, who leaves, who stays silent `[P1:15 RM-CS1, RQ-25]`.
- **Blocking-critical** directions: doors, hands, object states, entrances, order of actions `[P1:15 RM-O1, RM-CS5]`.
- **Before-state vs event** written together `[P1:15 RM-CS2]`.
- **Screen- or camera-relative** wording, camera notes inside extensions ("(O.S. for the jury shot)") → world terms;
  the shot goes to directing `[P1:15 RM-E3, RM-E5]`.
- **Script vs canon** contradictions in physical facts (a fixture, a finish, a forbidden effect) → information for
  production design and a question; story facts → fcc-story-development `[P1:EXP OS-19; P1:15 RQ-31]`.
Often the right output is no text change at all: an interpretation note to the owning skill. Propose a text change
only when departments would otherwise read the line differently.

## Meaning-change test
Ask, per proposal: would a careful reader of the locked text and of the proposed text imagine the same events, the
same knowledge for each character and the same relationship at the end? Yes → `none`. Unsure → `possible`. No →
`yes`. Anything other than `none` needs `story_impact` and fcc-story-development's review; all proposals on approved
text are reserved whatever the class. Dialogue wording changes are never `none`.

## Revision proposals (`assets/templates/revision-proposal.yaml`)
One file per set. `original` is verbatim (the validator finds it in the locked text). `reason.ref` points at a note,
a finding or a production issue. `impact` names the departments, the units (scene/shot ids) and what it invalidates
(locks, frames, clips that used the line) so fcc-wf-change-request can price it. Status stays `draft-for-owner`.

## Revision marking
- Changed lines carry an asterisk in the right margin; revision sets are dated and named by colour in the project's
  order. A film-school deck lists amendments issued as "White Pink Blue Green Yellow and so on", triggered by location,
  actors, weather and schedule `[VP; S-P3-sdev-01]`; the full colour order is a production convention `[PK]`.
- After lock, scene numbers do not change: inserted scenes take A/B suffixes, omitted scenes stay as "OMITTED"; page
  numbers likewise (A pages) `[PK; 02A C1.14]`.
- In AI-native production each revision set also names its hash, so locks and gates can see that inputs changed
  (fcc-production-records locks).

## Authorship, guild and eligibility flags (VOLATILE — re-verify before relying on them)
- Authorship is human. The skill never writes "written by" for itself or puts a person's name on text the person did
  not author; it records which human decided what (selection, arrangement, modification) `[VP; S-AN-62] [AR]`.
- WGA terms (2023 MBA, kept in the 2026 MOA): AI is not a writer and its output is not literary material; a company
  cannot require a writer to use AI; it must disclose AI-generated material given to a writer `[VP; S-AN-53,
  S-GAP-23, S-GAP-24]`. Flag this whenever a guild writer or signatory production is involved.
- Academy rules (99th Awards): screenplays must be human-authored; branches weigh how far a human was at the heart of
  the creative authorship `[VP; S-GAP-21]`.
- A major screenwriting fellowship declares scripts with AI-generated dialogue, characters or scene descriptions
  ineligible `[VP; S-P3-sw-02]`. Competitions differ; check each one's current rules.
- These are flags for the owner and counsel; the skill never decides a rights or eligibility question.

## Checks (scripts/check_revision_proposal.py)
RP-01 header and status · RP-02 item fields and enums · RP-03 original found verbatim in the locked text · RP-04
meaning change needs story impact; dialogue changes are never "none" · RP-05 no-op proposal · RP-06 the skill never
sets accepted/applied · RP-07 proposed text required unless flag/question · RP-08 impact lists what it invalidates ·
RP-09 locked-file hash matches the header. A pass does not prove the proposal keeps the meaning or the voice: that is
judgement for story-development, the writer and the owner.
