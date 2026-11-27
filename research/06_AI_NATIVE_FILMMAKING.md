# 06 — AI-Native Filmmaking: Translating Professional Disciplines into AI-Assisted Production

Workstream AN · Phase 1 research · 2026-11-24 · Status: draft for lead consolidation and independent audit
Sources: `research/_work/sources_AN.md` (IDs `S-AN-NN`). Claim labels per `research/_work/RESEARCH_PLAN.md`.

> Labelling note. `[VP]` is used only where the cited source was INSPECTED this session. Where the only support is
> search-snippet text, the claim is marked `[HY]` with "(snippet)" and the source ID, so the audit can re-check it
> (written `[HY; S-AN-NN (snippet)]`, the package-wide form for a deliberate HY; `RESEARCH_PLAN.md`) ⟨upd audit F-22⟩.
> All web sources of this file were read through a fetch-and-summarise tool and are logged `INSPECTED (summary)`: their
> gist supports `[VP]`, but its wording is not quotable. Phrase-length quotes were re-checked against the raw page and
> corrected or turned into paraphrase where they drifted (`_work/sources_AN.md` header). Not re-checked: one- to three-word
> terms and titles (e.g. "hero frame", "same-read", "The Bends", "AI technical director") and S-AN-54 (HTTP 429);
> treat them as unverified wording ⟨upd audit F-08⟩.
> Model- or provider-specific facts are marked **VOLATILE** and dated; they are examples, not Skill content.

---

## 0. Governing stance

1. **Cinema sets the bar; models are measured against it.** The quality standard for a shot is the same whether it was
   photographed, animated or generated: readable intent, motivated camera, a believable performance, continuity,
   physical credibility within the film's own rules, and sound that sells the image `[AP]`. A model limitation is a
   production constraint to plan around (as a budget or a weather window is). It does not change what "good" means
   `[AR]`.
2. **"Looks real" is not "is right."** Physics-IQ found physical understanding in leading video models "severely
   limited, and unrelated to visual realism" `[VP; S-AN-21]`. VBench-2.0 separates "superficial faithfulness"
   (per-frame aesthetics, temporal consistency, basic prompt adherence) from "intrinsic faithfulness" (physical laws, commonsense
   reasoning, anatomical correctness, compositional integrity) `[VP; S-AN-16]` ⟨upd audit F-08: quote re-checked against the raw page⟩. Review therefore cannot stop at whether a frame is pretty `[AR]`.
3. **Three verification horizons.** Every topic below sorts its checks into what can be verified:
   - **Pre-generation (PRE):** on the plan: script, references, previs, camera math, consent and rights. This is cheap,
     deterministic and catches most canon violations before any credits are spent `[AI]`.
   - **Per-shot (SHOT):** on one generated clip: identity, sync, artifacts, physics, framing against previs `[AI]`.
   - **In sequence (SEQ):** only in an edit: eyeline and screen direction across cuts, pacing, performance arc,
     whether the shot "cuts", sound continuity, cumulative identity drift `[AI]`. This mirrors the brief's §9
     requirement and the traditional dailies → assembly → cut progression `[AP]`.
4. **Metrics are instruments, not judges.** Automated scores catch regressions and flag candidates for human review.
   They do not certify artistic quality. Several standard metrics can be gamed by static or blurred output (§3)
   `[VP; S-AN-12, S-AN-13, S-AN-18]`.

---

## 1. Topic-by-topic translation

Each topic uses the same fields: **Descends from**, **What is new**, **Durable principles**, **Volatile implementation
knowledge**, **Verification (PRE / SHOT / SEQ)**, **Metrics**, **Failure modes**, **Risks / ethics / legal**.

### Cluster A — Identity and performance

#### 1.1 Character identity consistency

- **Descends from:** casting; costume, hair and make-up (HMU) continuity bibles; the script supervisor's continuity
  notes; character design turnarounds and model sheets in animation; the digital-double "asset" in VFX `[AP]`.
- **What is new:** identity is no longer guaranteed by having the same physical actor. It has to be re-imposed every
  time a shot is generated, and it degrades in its own ways: drift within a shot, drift between shots, and blending
  between characters `[AI]`. Research shows identity and motion are coupled inside current diffusion transformers.
  Transferring motion tends to transfer identity too, so stronger identity locking can cost motion `[VP; S-AN-10]`.
- **Durable principles:**
  - Identity is a *canon asset*. It is defined once (a reference pack: neutral front, three-quarter and profile views,
    full body, key expressions, costume states, scale against a known object), approved, versioned and then only
    referenced `[AI]`.
  - Identity covers more than the face: silhouette, proportions, gait, hands, hair, costume state per scene, age state,
    injuries and dirt progression. Traditional continuity tracks all of these `[AP]`.
  - Lock identity before motion. Approve stills before animating them, because a defect in the still is carried into
    every frame `[AI]`.
- **Volatile knowledge:** which conditioning mechanism works best (fine-tuned adapters, reference-image slots, "element"
    or "character" features, face-ID encoders), how many references a product accepts, and drift rates per model.
    These belong in dated capability cards (§5) `[AR]`.
- **Verification:**
  - PRE: reference pack complete and approved; costume state for this scene stated; character count in frame stated.
  - SHOT: face-identity similarity of every detected face track against the reference pack; costume and prop checklist
    by VLM plus human; check for identity swaps between characters.
  - SEQ: cumulative drift across the scene (compare the first and last shot of the scene, not only neighbours); review
    of identity at matching angles across cuts.
- **Metrics:** cosine similarity of face embeddings in an ArcFace-class space. This is the "FaceSim-Arc" practice used
  in identity-preserving video papers, alongside a second embedding space (CurricularFace, "FaceSim-Cur")
  `[VP; S-AN-01, S-AN-09]`. The same authors report face-region FID only "as a reference" because it aligns poorly with
  human perception `[VP; S-AN-09]`. For non-face identity (costume, body, creatures), self-supervised features such as
  DINO are used for VBench "subject consistency" `[VP; S-AN-13]`, but that measures frame-to-frame stability, not match
  to a canon reference `[AI]`.
- **Limits of the metrics:** thresholds are not universal and must be calibrated per character, per lighting regime
  and per embedding model `[AI]`. Recognition embeddings are built to be invariant to pose, lighting and expression, so
  they may miss make-up, ageing or costume errors that matter to continuity `[HY]`. They are unreliable on stylised,
  animated or non-human characters `[HY]`. A high score cannot tell an intentional transformation (ageing, disguise)
  from drift. The canon must record such intended changes `[AI]`.
- **Failure modes:** gradual facial drift over long clips; "averaging" of two characters in the same frame; identity
  collapsing toward a generic face; costume details changing between shots; hands and teeth inconsistent `[HY]`.
- **Risks / legal:** a real person's face used as identity reference is a likeness use. For union performers, the
  SAG-AFTRA digital-replica consent and compensation regime applies (§4) `[VP; S-AN-54, S-AN-55]`. ArcFace's authors
  show faces can be synthesised back from feature vectors `[VP; S-AN-01]`, so stored embeddings should be treated as
  biometric personal data. Under GDPR, biometric data processed for unique identification is a special category
  `[PK]`.

#### 1.2 Character performance reference libraries

- **Descends from:** casting tapes and chemistry reads; acting-coach work and rehearsal footage; animators filming
  themselves as reference; performance capture (body, face, finger, eye); the facial action vocabulary of FACS
  `[AP]` (FACS: Ekman & Friesen `[PK]`).
- **What is new:** a performance can be authored apart from the body that renders it. A "driving" performance (a
  recorded human, a mocap take, or a previs animation) can be transferred onto a generated character. This creates a
  new asset class: a curated, rights-cleared library of performance takes indexed by emotional beat, intensity,
  tempo, gaze behaviour and physical business `[AI]`.
- **Durable principles:**
  - A performance is defined by the character's objective and action in the beat (what the character wants and does),
    not by expression labels. Notes such as "smile" produce indicating, not acting `[AP]`. A library entry should be
    tagged with the beat it serves, not only the emotion it shows `[AI]`.
  - Directors give actable direction (verbs, objectives, circumstances). That vocabulary carries over to reference
    selection and to prompt or brief writing `[AP → AI]`.
  - Performance consistency means the character's behavioural signature (tempo, gestures, stillness, how they listen)
    stays stable across scenes while varying with the arc `[AP]`.
- **Volatile knowledge:** which tools accept driving video, which accept skeleton or face rigs, and how faithfully
  timing is kept. Dated capability cards `[AR]`.
- **Verification:** PRE: a beat breakdown (objective, obstacle, tactic) for each shot, with a reference take chosen
  and rights confirmed. SHOT: the reference timing is preserved (pose-track alignment); no "dead eyes" (gaze behaviour);
  no exaggeration or indicating. SEQ: the performance arc reads across the scene, and reactions and listening are
  present.
- **Metrics:** none that is validated for acting quality `[OQ]`. Partial proxies: pose and keypoint trajectory
  similarity to the driving take, and head, mouth and eyebrow dynamics. THEval measures these dynamics and finds that
  while many models "excel in lip synchronization, they face challenges with generating expressiveness and artifact-free
  details" `[VP; S-AN-04]` ⟨upd audit F-08: quote re-checked against the raw page⟩. Acting quality remains a
  human-review dimension `[AR]`.
- **Failure modes:** the driving actor's identity leaking into the target (identity–motion coupling) `[VP; S-AN-10]`;
  over-smoothed micro-expressions; performances that are technically synced but emotionally flat `[VP; S-AN-04]`.
- **Risks / legal:** a recorded performance of a union performer reused to drive another character may fall under
  digital-replica or digital-alteration rules, depending on the contract and jurisdiction `[OQ]`. Library entries
  need consent scope (project, purpose, duration) recorded as metadata `[AR]`.

#### 1.3 Voice identity and performance consistency

- **Descends from:** voice casting; dialogue direction; production sound and boom technique (perspective matching);
  dialogue editing; ADR; dubbing and voice matching for localisation `[AP]`.
- **What is new:** zero-shot voice cloning from very short samples. VALL-E reported "personalized speech with only a
  3-second enrolled recording" and preservation of the prompt's emotion and acoustic environment `[VP; S-AN-08]`.
  Voice identity is therefore cheap to copy and easy to contaminate. Room tone and mic colour in the reference leak
  into every line `[AI]`.
- **Durable principles:** voice identity (timbre, accent, age) and vocal performance (intent, rhythm, intensity) are
  separate and both need direction `[AP]`. Perspective must match picture: close shot, close sound; wide shot, more
  room `[AP]`. Dialogue is directed in context, not as isolated lines `[AP]`.
- **Volatile knowledge:** which systems support speech-to-speech conversion (keeps the human performance and changes
  timbre) versus text-to-speech (synthesises the performance), emotion controls, and language coverage `[AR]`.
- **Verification:** PRE: voice reference is clean, dry and consented; pronunciation guide; per-line intent notes.
  SHOT/line: speaker-embedding similarity to the canon voice; intelligibility (ASR word error rate against the script
  `[PK]`); loudness and noise floor. SEQ: consistent room and perspective across cuts; the emotional arc of the scene;
  no "same-read" monotony across lines.
- **Metrics:** cosine similarity between speaker-verification embeddings (for example an ECAPA-TDNN-class model,
  `[VP; S-AN-07]` for the model; its use as a continuity gate is `[AI]`). ASR-based WER for intelligibility `[PK]`.
  No validated automatic metric exists for vocal *acting* `[OQ]`.
- **Failure modes:** timbre drift between sessions; prosody that does not fit the scene; the reference's acoustic
  environment copied into the output `[VP; S-AN-08]`; mispronounced names; emotional flatness `[HY]`.
- **Risks / legal:** consent is the central constraint. The Tennessee ELVIS Act (effective 1 July 2024) added voice to
  the state's right of publicity and reaches tools whose primary purpose is unauthorised replication
  `[HY; S-AN-63 (snippet)]` ⟨upd audit F-22⟩. The US NO FAKES Act was reintroduced in 2025 and revised in May 2026. As found, it had
  been advanced by the Senate Judiciary Committee but not enacted `[HY; S-AN-64 (snippet)]` ⟨upd audit F-22⟩. The SAG-AFTRA 2026
  Television Animation tentative agreement reportedly requires consent before a voice replica dubs a performance into
  another language `[HY; S-AN-65 (snippet)]` ⟨upd audit F-22⟩.

#### 1.4 Natural interaction between characters

- **Descends from:** blocking and staging; eyeline discipline; fight and stunt choreography; intimacy coordination;
  the 180° rule and screen direction; over-the-shoulder coverage grammar `[AP]`.
- **What is new:** models struggle to bind attributes and actions to the right entity. Contrastive vision-language
  models behave like "bags-of-words" (the paper's title term) on relations, attribute binding and order `[VP; S-AN-28]` ⟨upd audit F-08: quote re-checked against the raw page⟩. Plausibly the same
  weakness shows up when two characters must do different things to each other `[HY]`. Physical contact (hand-offs,
  embraces, fights) also crosses the physics-plausibility gap `[VP; S-AN-19]`.
- **Durable principles:** every interaction has a choreography written down before shooting: who initiates, contact
  points, eyelines and the beat it serves `[AP]`. Spatial geometry between characters must agree with the coverage
  plan `[AP]`.
- **Volatile knowledge:** whether a system can take per-character references in one generation, region-level prompts
  and pose control for several people `[AR]`.
- **Verification:** PRE: overhead blocking diagram; an eyeline map for every setup; contact choreography. SHOT: each
  person tracked with an identity score per track (detects swaps); hand and contact plausibility (human); eyelines
  converge. SEQ: eyeline match and screen direction across reverses; continuity of the contact state (who holds the
  cup).
- **Metrics:** identity per track (1.1); a pose-based contact check `[HY]`; human review for intent. VBench "multiple
  objects", "human action" and "spatial relationship" dimensions exist for benchmarking but are coarse
  `[VP; S-AN-13]`.
- **Failure modes:** limbs merging; actions given to the wrong character; eyelines that never meet; the two faces
  blending; impossible grips `[HY]`.
- **Risks / legal:** simulated intimacy or violence involving a real person's likeness needs specific consent. Under
  the 2023 SAG-AFTRA terms, digital-replica use in nudity or simulated sex scenes required explicit consent `[PK]`.
  Verify against the 2026 text.

#### 1.5 Lip synchronization

- **Descends from:** sync sound practice (slate and clap, timecode); picture and dialogue editing sync; ADR looping;
  foreign-language dubbing and lip-matched adaptation `[AP]`.
- **What is new:** the image can be changed to match the audio (visual dubbing), not only the reverse `[AI]`.
- **Durable principles:** sync errors are perceived most at plosives and bilabials, and viewers forgive less in close
  shots `[PK]`. Lip sync serves performance. A perfectly synced but lifeless mouth is still a failed take
  `[VP; S-AN-04]`.
- **Volatile knowledge:** which lip-sync models are available, how they degrade at resolution, and how they handle
  profiles and occlusion `[AR]`.
- **Verification:** PRE: final, locked audio (do not sync to temp dialogue); shot size known. SHOT: SyncNet-based
  offset and confidence; human check at close sizes; inner-mouth and teeth artifacts. SEQ: consistency across angles
  of the same line, overlaps, off-screen lines.
- **Metrics:** **LSE-D** (mean SyncNet audio–lip embedding distance, lower is better) and **LSE-C** (mean SyncNet
  confidence, higher is better). Wav2Lip introduced these as benchmark metrics using the public SyncNet of Chung &
  Zisserman `[VP; S-AN-02]` (`S-AN-03` SNIPPET). The real LRS2 reference values are LSE-D 6.736 and LSE-C 7.838
  `[VP; S-AN-02]`, so a generated clip can be compared against real-video levels. A sync-versus-visual-quality
  trade-off was reported (the GAN variant had lower FID and slightly worse sync) `[VP; S-AN-02]`.
- **Known weaknesses:** LSE scores depend on face cropping and margin `[HY; S-AN-05 (snippet)]` ⟨upd audit F-22⟩. One evaluation reports
  very low correlation with human ratings, and some methods "outperform the ground truth by a large margin" on them
  `[HY; S-AN-04 (snippet)]` ⟨upd audit F-22⟩ ⟨upd audit F-08: quote re-checked against the raw page⟩ (wording from the S-AN-04 full text; the S-AN-06 page does not contain it). A 2AFC study found SyncNet metrics of limited effectiveness `[HY; S-AN-06 (snippet)]` ⟨upd audit F-22⟩.
  **Policy:** use the LSE-D offset as a gross-error detector (a sustained offset means the clip is broken). Do not use
  it as a quality ranking `[AR]`.
- **Failure modes:** "rubber mouth"; blurred teeth; sync breaks on side profiles; over-articulation `[HY]`.
- **Risks / legal:** visual dubbing of a real performer changes their performance. Under SAG-AFTRA terms, digital
  alteration beyond listed exemptions (cosmetic, continuity, timing, ratings) needs consent `[VP; S-AN-54]`. Also see
  S-AN-65 on dubbing.

#### 1.6 Audio replacement (ADR analogue)

- **Descends from:** ADR and looping. A sound editor or ADR supervisor marks the lines to replace; the actor re-performs
  to picture across several takes; the lines are fitted and time-stretched `[VP; S-AN-40]`. Also dialogue editing,
  room-tone matching, walla and group ADR `[AP]`.
- **What is new:** four routes now exist: (a) a human re-performs (classic ADR); (b) speech-to-speech conversion keeps
  a human performance in a canon voice; (c) TTS in a canon voice; (d) visual re-sync of picture to new audio (1.5).
  Each route moves authorship and consent differently `[AI]`.
- **Durable principles:** the replacement has to match perspective, room, energy and sync of the original, or the
  audience hears the cut `[AP]`. Script changes made in ADR are writing changes and go through the writer and director
  `[AP]`. Under the WGA terms, AI output is not literary material `[VP; S-AN-53]`.
- **Verification:** PRE: ADR cue list with reason codes (noise, performance, line change, censorship). SHOT/line:
  speaker similarity, WER, loudness and room match (spectral comparison against production room tone `[HY]`).
  SEQ: invisibility in context, judged on playback in the cut.
- **Metrics:** as in 1.3; LSE offset where the mouth is visible.
- **Failure modes:** dry booth sound against a reverberant picture; energy mismatch (a shouted scene with a calm
  replacement); sync drift `[AP]`.
- **Risks / legal:** consent for voice replication (1.3); union rules on replica use (§4).

### Cluster B — Space, geometry and camera

#### 1.7 Spatial consistency

- **Descends from:** location scouting and set plans; the production designer's floor plans and elevations; overhead
  blocking diagrams; the 180° line and screen direction; the script supervisor's continuity of positions; matching
  lighting direction `[AP]`.
- **What is new:** a generated shot has no underlying set. Each shot invents its own space unless that space is
  imposed through references, geometry or control signals. Doors move, windows multiply, and distances change `[AI]`.
  Practitioners at ETC@USC report shot-to-shot consistency of character and setting as the central challenge on a
  fully generated short `[HY; S-AN-51 (snippet)]` ⟨upd audit F-22⟩.
- **Durable principles:** a scene has one space. Every setup is a camera placed in that space. Shots are derived from
  the space; the space is not inferred from the shots `[AP → AI]`. Screen direction and light direction are properties
  of the space and camera and must be planned `[AP]`.
- **Volatile knowledge:** which systems accept depth, layout or 3D-render conditioning; camera-path controls `[AR]`.
- **Verification:** PRE: floor plan with camera positions; a list of landmark features (door, window, key furniture);
  light-direction map. SHOT: landmark presence and relative position (VLM plus human); camera position consistent with
  the plan (estimated horizon and vanishing lines); light direction. SEQ: screen direction and eyeline across the cut;
  geography readable to a first-time viewer.
- **Metrics:** no standard metric for cross-shot spatial consistency. Candidates: multi-view geometric consistency by
  running SfM on frames from different shots of the same set, where failure to register indicates inconsistency
  `[HY]`. Geometric-consistency metrics for generated video are emerging (e.g. GeCo) `[HY; S-AN-25 (snippet)]` ⟨upd audit F-22⟩.
- **Failure modes:** architecture morphing during camera moves; a window wall that is on the left in the wide and on
  the right in the close-up; furniture scale changes; light source flipping `[HY]`.

#### 1.8 Environment reconstruction (photogrammetry, NeRF, 3D Gaussian splatting)

- **Descends from:** location survey and LiDAR scanning on VFX shoots; photogrammetry for set extension and digital
  doubles; HDRI capture for lighting reference; matte painting `[AP]`.
- **What is new:** radiance-field methods produce photoreal novel views from photographs. NeRF needs only "images with
  known camera poses" `[VP; S-AN-31]`. 3D Gaussian Splatting initialises Gaussians from SfM sparse points and renders
  novel views in real time (≥30 fps at 1080p) `[VP; S-AN-32]`. Both depend on structure-from-motion camera solves of
  the kind COLMAP provides `[VP; S-AN-33]`. A real or generated location can become a reusable 3D "set" from which any
  camera angle can be rendered as a guide or as a plate `[AI]`.
- **Durable principles:** the reconstruction is a *set*, and the production designer and DP approve it as one `[AI]`.
  Capture discipline decides quality: overlap, fixed exposure, avoiding moving objects, coverage of the angles the film
  needs `[PK]`. Baked lighting in a capture is the capture day's lighting. Relighting is a separate problem `[PK]`.
- **Volatile knowledge:** which radiance-field implementation, which compression, and which engine or DCC plug-ins
  load splats `[AR]`.
- **Verification:** PRE: the shot list says which angles the set must support; capture plan. After reconstruction:
  held-out-view error (PSNR/SSIM/LPIPS on photos left out of training `[PK]`), floaters, scale calibration against a
  known dimension. SHOT: renders from planned cameras match the floor plan.
- **Failure modes:** floaters and holes outside the captured region; view-dependent shimmer; wrong scale; lighting
  that cannot match a new time of day `[PK]`.
- **Risks / legal:** location capture rights, private-property and artwork-in-frame clearance, recognisable people in
  captures `[PK]`.

#### 1.9 3D scene geometry

- **Descends from:** set construction drawings; virtual art department (VAD); layout in animation; CG scene assembly
  `[AP]`.
- **What is new:** proxy geometry can serve as the *control signal* for generation (depth, normals, segmentation, edge
  maps), with the generator acting as a renderer. ETC's "The Bends" reportedly broke scenes into simple 3D shapes and
  used generative AI to retexture them, and used storyboards through structure control to hold framing
  `[HY; S-AN-51 (snippet)]` ⟨upd audit F-22⟩.
- **Durable principles:** geometry carries the truth about space, scale and occlusion; generation adds surface and
  life `[AI]`. One scene-description source of truth should hold all departments' contributions. OpenUSD's
  non-destructive layers (with references, payloads, variants, inherits and specializes) let several artists work in
  separate layers with "a clear audit trail" `[VP; S-AN-35]`.
- **Volatile knowledge:** which control types each generator accepts; strength settings `[AR]`.
- **Verification:** PRE: scene units and scale (see the USD units trap in 1.11); every set piece named and versioned.
  SHOT: overlay the generated frame on the control render (edge or depth agreement) `[HY]`.
- **Failure modes:** the generator ignores the geometry under strong prompts; texture "swims" across surfaces; scale
  errors propagate from wrong units `[HY]`.

#### 1.10 Blender-based blocking and previsualization

- **Descends from:** storyboards, animatics and 3D previs. Previs plans camera, staging, lighting, art direction,
  editing, timing and technical feasibility before shooting `[VP; S-AN-39]`. Industry practice also distinguishes
  pitchvis, techvis and postvis `[HY; S-AN-39 (snippet)]` ⟨upd audit F-22⟩.
- **What is new:** previs can be *the* production input, not just a plan. Its renders (depth, pose, camera path)
  condition generation directly, and a cheap previs can be reviewed by the director before any credits are spent
  `[AI]`. Blender is an open, scriptable tool for this. Its camera model exposes focal length or FOV, lens shift
  ("equivalent to rendering an image with a larger FOV and cropping it off-center"), clipping, sensor fit and size (presets
  can match real-world cameras), and DOF with focus object or distance, F-stop, blade count, rotation and anamorphic ratio
  `[VP; S-AN-34]` ⟨upd audit F-08: quote re-checked against the raw page⟩; the earlier quote "useful for matching a real camera" was not in the raw page and is now a paraphrase.
- **Durable principles:** block for story first: who moves where and why. Then place cameras to cover the blocking;
  never the reverse `[AP]`. Previs that is approved becomes a creative decision and is binding in review (brief §10:
  reviewers must not "correct" approved choices) `[AR]`. Techvis-level data (lens, height, distance, path, timing) is
  what makes previs useful downstream `[AP]`.
- **Volatile knowledge:** the Blender version and its Python API details; add-ons; export paths into specific
  generators `[AR]`.
- **Verification:** PRE: this is where most checks live. Screen direction, eyelines, coverage completeness, lens
  choices against the look book, the cut-together animatic (a sequence-level check made *before* generation) `[AI]`.
  SHOT: generated frame against the previs frame (framing, subject positions, horizon).
- **Metrics:** deterministic geometry checks inside the DCC: camera-to-subject distance, angle against the 180° line,
  frame occupancy of the subject's bounding box, which objects are visible `[AI]`.
- **Failure modes:** previs too detailed (the team polishes previs instead of deciding); previs ignored downstream;
  camera data lost on export (units, sensor) `[HY]`.

#### 1.11 Camera and lens simulation (focal length, sensor size, FOV, DOF; virtual-camera parity)

- **Descends from:** cinematography and camera assisting: lens choice, format, focus pulling, the DOF calculators and
  tables used by ACs `[AP]`.
- **What is new:** generative models have no optics. A lens name in a prompt is a statistical style cue, not a
  projection. Parity has to be imposed (through a control render) or checked after the fact. It cannot be assumed
  `[HY]`.
- **Durable principles (optics, valid for any renderer):**
  - **Angle of view:** α = 2·arctan(d / 2f), with d the sensor dimension and f the effective focal length. 36×24 mm
    with 50 mm gives about 39.6° horizontal, 27.0° vertical, 46.8° diagonal. At close focus the effective focal length
    grows, f = F(1+m) `[VP; S-AN-38]`.
  - **Depth of field (approximate, subject distance ≫ f):** DOF ≈ 2·u²·N·c / f². The focus distance is the harmonic
    mean of the near and far limits `[VP; S-AN-37]`. Hyperfocal distance H ≈ f²/(N·c) + f `[PK]`.
  - **Circle of confusion** depends on format and viewing conditions. For 35 mm motion picture, 0.05 mm was the
    traditional value and 0.025 mm is modern practice `[VP; S-AN-37]`. A CoC must be stated with any DOF claim `[AR]`.
  - **Format equivalence:** for the same framing and f-number, a smaller format yields deeper DOF. Matching a look
    across formats means scaling focal length by the crop factor and adjusting aperture `[VP; S-AN-37]` (summarised).
  - **Perspective** (the relative size of foreground and background) depends on camera *position*, not focal length.
    Focal length only crops `[AP]`.
- **Interchange traps (durable lessons, specific values volatile):** USD camera filmback and focal length are in
  *tenths of a scene unit*, which are millimetres only when the scene unit is centimetres. Focus distance and clipping
  are in scene units. `fStop = 0` disables DOF. The default horizontalAperture is 20.955 `[VP; S-AN-36]`. Blender
  exposes sensor size and fit separately from resolution `[VP; S-AN-34]`. Default values (e.g. Blender 50 mm on a
  36 mm sensor `[PK]`) must never be relied on implicitly. Every shot record states focal length, sensor width and
  height, sensor fit, focus distance, f-stop and CoC `[AR]`.
- **Verification:** PRE: lens package per scene from the look book; DOF computed for each setup; check that the
  intended background blur is physically possible at that distance and stop (a common "impossible shot" source)
  `[AI]`. SHOT: estimate FOV and horizon from the generated frame (vanishing-point or learned single-image calibration
  `[PK]`) and compare with the plan; check that focus falls on the intended subject. SEQ: lens progression across a
  scene matches the intent (e.g. tightening for escalation).
- **Failure modes:** "50mm" prompts producing wide-angle distortion; DOF too shallow for the stated stop and distance;
  focus breathing or jumping; inconsistent bokeh shape when the canon specifies anamorphic `[HY]`.

### Cluster C — Generation operations and their qualities

#### 1.12 Image-to-video generation (keyframe-to-video)

- **Descends from:** the animation workflow of key poses → in-betweens; the approved frame as contract (the
  storyboard frame or the "hero frame" of VFX look development) `[AP]`.
- **What is new:** a single approved still is extrapolated into motion. Benchmarks now evaluate image-to-video
  specifically: VBench++ adds an I2V suite with adaptive aspect ratios `[VP; S-AN-15]`.
- **Durable principles:** the keyframe is approved for composition, identity, lighting and design *before* motion
  `[AI]`. Motion is directed through action, camera move and timing, like a shot description, not left to the model
  `[AP]`. Keep the motion short and simple where the physics is risky (see 1.15) `[AI]`.
- **Volatile knowledge:** clip lengths, end-frame support, motion-strength controls, camera-motion presets `[AR]`.
- **Verification:** PRE: keyframe approved; action described in beats with timing; camera move specified. SHOT:
  first-frame fidelity (the start of the clip matches the keyframe); identity over time (1.1); dynamic degree is not
  zero when motion was requested; temporal artifacts. SEQ: in and out points cut against neighbours.
- **Metrics:** VBench dimensions applied per shot: subject consistency (DINO), background consistency (CLIP),
  temporal flickering, motion smoothness (AMT interpolation), dynamic degree (RAFT flow) `[VP; S-AN-13]`.
  **Caveat:** the authors note that "relatively static scenes can 'cheat'" consistency, so consistency must always be
  read together with dynamic degree `[VP; S-AN-13]`.
- **Failure modes:** "slow-motion stillness" (the model avoids motion); camera moves that contradict the plan; late
  identity drift; morphing at the end of clips `[HY]`.

#### 1.13 Multi-shot generation

- **Descends from:** coverage (master, singles, overs, inserts); continuity across setups; the shot list; scene
  blocking `[AP]`.
- **What is new:** systems that generate several shots in one pass, or that carry a "memory" of entities across
  shots. 2025–2026 research converges on entity memory banks and entity-consistency benchmarks (StoryMem, VideoMemory,
  EntityBench with 2,491 shots tracked per entity) `[HY; S-AN-26 (snippet)]` ⟨upd audit F-22⟩. Training-free cross-shot feature sharing
  has also been shown `[VP; S-AN-10]`.
- **Durable principles:** a multi-shot generation is a *scene* and is reviewed against the shot list and the
  continuity bible like any coverage `[AI]`. The editor, not the generator, decides the cut. Generated multi-shot
  sequences are raw material, and coverage should leave the editor choices (handles, alternative sizes) `[AP → AI]`.
- **Volatile knowledge:** maximum shots per call, whether cuts can be specified, per-shot control `[AR]`.
- **Verification:** PRE: shot list with sizes, angles and durations; continuity bible. SHOT: per-shot checks plus
  cross-shot identity matrix (every character × every shot). SEQ: screen direction, eyeline, rhythm.
- **Failure modes:** shots that are near-duplicates (no real coverage variety); cuts that break the 180° line;
  identity blending across shots `[HY]`.

#### 1.14 Reference-conditioned generation

- **Descends from:** look books, mood boards, art department reference, costume fittings, the DP's lighting
  references, the colourist's reference stills `[AP]`.
- **What is new:** references become direct model inputs with *roles*. A reference may act as identity, style,
  layout, colour or lighting, and models may mix up roles (a style reference leaking identity, for instance) `[AI]`.
- **Durable principles:** every reference has a declared role and an approval status. References are canon assets
  under version control. Remove unapproved references from the pipeline, because what goes in tends to come out
  `[AR]`.
- **Volatile knowledge:** number and type of reference slots per product, role-tagging syntax `[AR]`.
- **Verification:** PRE: reference manifest (asset ID, version, role, rights status). SHOT: check that each reference
  did its job: identity similarity for identity refs, palette distance for colour refs, layout overlay for layout refs
  `[AI]`.
- **Metrics:** CLIP image–image or image–text similarity is commonly used. CLIPScore correlates with human caption
  judgments `[VP; S-AN-27]`, but contrastive VLMs fail at relations, attribute binding and word order
  `[VP; S-AN-28]`. **Policy:** CLIP-type alignment may flag gross mismatches. It must never decide whether the right
  character does the right thing `[AR]`.
- **Risks / legal:** third-party copyrighted references (film stills, artwork) as inputs raise infringement and
  provenance questions. C2PA lets input assets be recorded as ingredients `[VP; S-AN-43, S-AN-44]`.

#### 1.15 Temporal consistency

- **Descends from:** frame-to-frame stability standards in VFX and compositing (no flicker, no "boiling"), and the
  wider continuity discipline `[AP]`.
- **What is new:** per-frame hallucination. Textures can "swim", details can boil, and lighting can flicker without
  any cause in the scene `[HY]`.
- **Durable principles:** every change in the image needs a cause inside the story world `[AP → AI]`.
- **Metrics:**
  - **Optical-flow warping error:** E_warp warps frame t+1 to t with optical flow and averages the squared difference
    over non-occluded pixels `[VP; S-AN-18]`. **Caveat (from the authors):** "An extremely blurred video may have high
    temporal stability but with low perceptual similarity", so it must be paired with a perceptual or fidelity measure
    `[VP; S-AN-18]`.
  - **VBench temporal flickering** (MAE on static clips), **motion smoothness**, and **subject and background
    consistency** `[VP; S-AN-13]`.
  - **FVD:** a distribution-level metric with a human-correlation study `[VP; S-AN-11]`. It is *content-biased*:
    insensitive to severe temporal corruption, and it can be lowered by choosing low-motion videos `[VP; S-AN-12]`.
    **Policy:** FVD is for comparing models or pipelines over many clips. It is never a per-shot gate `[AR]`.
- **Verification:** SHOT: flicker and warping metrics plus human review at full resolution and frame by frame on
  suspect regions. SEQ: consistency across cuts (1.1, 1.7).
- **Failure modes:** boiling texture on faces and fabric; light pulsing; background details popping `[HY]`.

#### 1.16 Physical plausibility

- **Descends from:** stunt and SFX coordination; practical effects; the VFX discipline of physical reference
  (simulation artists study real footage); animation's principles of weight and timing `[AP]`.
- **What is new:** models imitate appearance statistics without simulating physics. In VideoPhy's human evaluation,
  the best model at the time (CogVideoX-5B) met both prompt and physics in only 39.6% of cases. That number is
  **VOLATILE**; the method is durable `[VP; S-AN-19]`. PhyGenBench found that scaling or prompt engineering does not
  fully fix physics, especially in dynamic scenarios `[VP; S-AN-20]`. A controlled study found models generalise
  in-distribution but fail out-of-distribution, behaving in a "case-based" way, with priority color > size > velocity >
  shape `[VP; S-AN-22]`.
- **Durable principles:** the film's physics may be stylised, but it must be *consistent with its own rules*. Weight,
  momentum, contact, fluids, cloth and hair behave the same way every time inside one film `[AP]`. Unusual physical
  events (novel interactions, unusual materials) are high-risk and should be planned as VFX or composites, not
  "one-shot" generations `[AI]`, supported by the OOD-failure finding `[VP; S-AN-22]`.
- **Verification:** PRE: flag physical-event shots in the breakdown (pours, collisions, falls, cloth, liquids, fire,
  glass); consider practical plates or simulation. SHOT: human review against real reference footage; VLM-based
  evaluators (VideoCon-Physics, PhyGenEval) as screening only `[VP; S-AN-19, S-AN-20]`. SEQ: cause and effect across
  cuts (the glass that broke stays broken).
- **Failure modes:** liquids that appear or disappear; objects passing through each other; weightless falls; hands
  passing through props; rigid objects bending `[HY]`.

#### 1.17 Object permanence

- **Descends from:** prop continuity (the props master and the script supervisor), set dressing continuity, "what is
  in hand" logs `[AP]`.
- **What is new:** objects can vanish, duplicate or change state with no cause, especially across occlusion.
  MemoBench (2026) tests "disappear-and-reappear" with state changes during occlusion `[VP; S-AN-24]`. Several
  occlusion and permanence benchmarks appeared in 2025–2026 `[HY; S-AN-25 (snippet)]` ⟨upd audit F-22⟩.
- **Durable principles:** every story-relevant prop has a state timeline (where it is, who holds it, its condition)
  `[AP]`. Permanence covers *state*, not just presence `[VP; S-AN-24]`.
- **Metrics:** a detector-plus-tracker check that penalises objects appearing or disappearing without an occlusion or
  frame-boundary reason, as proposed in the World Consistency Score. The proposal is not yet validated: its abstract
  reports no results `[VP; S-AN-23]`.
- **Verification:** PRE: prop state table per shot. SHOT: track key props; count them; check state. SEQ: state
  continuity across cuts.
- **Failure modes:** cups that refill; doubled objects; a held object that vanishes when a hand crosses it `[HY]`.

### Cluster D — Post-production and repair

#### 1.18 Compositing

- **Descends from:** VFX compositing: plates, mattes, roto, keying, grain matching, light wrap, colour management,
  the multi-pass CG render `[AP]`.
- **What is new:** generated elements arrive as flattened 8-bit, compressed, display-referred pixels, without passes,
  alpha or scene-linear data. ETC's "The Bends" reportedly needed "last mile" processing to bring 8-bit generated
  footage up to professional VFX, colour and a 35 mm print `[HY; S-AN-51 (snippet)]` ⟨upd audit F-22⟩.
- **Durable principles:** composite in a managed colour pipeline. Match black levels, grain or noise, lens
  characteristics (distortion, chromatic aberration, DOF) and light direction between elements `[AP]`. Prefer
  generating elements *for* compositing (clean plates, isolated elements) over fixing finished frames when the shot is
  complex `[AI]`.
- **Volatile knowledge:** which generators output alpha, higher bit depth or log/HDR; matte-extraction models `[AR]`.
- **Verification:** PRE: deliverable spec (resolution, bit depth, colour space) and whether generation output can meet
  it. SHOT: edge quality, grain match, black-level match, colour-space tagging. SEQ: grade continuity.
- **Failure modes:** banding from 8-bit sources pushed in the grade; mismatched grain; temporally unstable mattes
  `[PK]`.

#### 1.19 Generative artifact detection

- **Descends from:** technical QC (dead pixels, compression artifacts, dropped frames), VFX dailies notes, and
  broadcast and festival QC `[AP]`.
- **What is new:** a new class of defects (anatomy errors, text gibberish, morphing, boiling, physics breaks) and a
  separate question: is this content generated? These need different tools `[AI]`.
- **Durable principles:** two separate tasks: (a) **defect QC:** does this shot have visible errors that break the film?
  (b) **provenance:** what is the origin of this asset? (b) should be answered by provenance records (1.24), not by
  forensic guessing `[AR]`.
- **Evidence:** "real vs. generated" detectors are tested on cross-generator and degraded-video tasks (GenVideo)
  `[VP; S-AN-29]`. Independent re-evaluations report uneven generalisation, for example F1 collapsing on some
  benchmarks `[HY; S-AN-30 (snippet)]` ⟨upd audit F-22⟩. VBench-2.0 uses anomaly-detection methods for human-fidelity defects
  `[VP; S-AN-16]`.
- **Verification:** SHOT: automated screens (hand and finger count, face-landmark plausibility, text legibility,
  flicker, flow discontinuity) feed a human checklist. Humans review at full resolution, frame by frame, on flagged
  segments `[AI]`.
- **Failure modes of the detectors:** false confidence on new generators; brittleness to compression `[VP; S-AN-29]`.

#### 1.20 Shot repair and regeneration

- **Descends from:** VFX fix-it work (paint, roto, cleanup), reshoots and pickups, editorial "cheats" (cut away,
  flop, punch-in, speed ramp) `[AP]`.
- **What is new:** a defective shot can be partly regenerated (region inpaint, temporal extension, re-render from the
  same keyframe), so "reshoot or fix" becomes a cost decision taken many times a day `[AI]`.
- **Durable principles:** a repair-decision ladder, cheapest first: (1) **editorial fix:** trim, cut away, reorder;
  most defects live in a few frames; (2) **local repair:** region regeneration or paint; (3) **re-generation from the
  approved keyframe**; (4) **re-plan:** the shot design was wrong (the physics was too hard, the blocking unclear)
  `[AI]`. Repairs must not drift from approved creative decisions. A regenerated region is a new version and gets
  re-reviewed `[AR]`. Track **why** a shot failed (defect taxonomy) so the plan improves, not only the shot `[AR]`.
- **Verification:** SHOT: diff against the previous version (what changed, where) and re-run all per-shot gates. SEQ:
  repaired shot re-reviewed in the cut.
- **Failure modes:** "regeneration roulette" (trying again without diagnosis); repairs that fix one defect and create
  another; uncontrolled scope creep of the regenerated region `[HY]`.

### Cluster E — Production management

#### 1.21 Generation cost optimisation

- **Descends from:** budgeting and scheduling (line producer, UPM); shooting ratios; coverage planning; previs used to
  avoid expensive shoot days; VFX bidding by shot complexity `[AP]`.
- **What is new:** costs are per attempt, and the failure rate per attempt is high and varies by shot type. The main
  levers are (a) fewer attempts per accepted shot and (b) failing cheaply early `[AI]`.
- **Durable principles:**
  - **Fidelity ladder:** text → layout or previs → still → low-resolution or short motion test → final render.
    Approval at each rung is the gate to the next `[AI]`.
  - **Classify shot risk before budgeting:** dialogue close-up, simple move, multi-character interaction, physical
    event and novel physics have very different expected attempts `[HY]`.
  - **Measure, don't guess:** track attempts per accepted shot, cost per accepted shot and cost per finished minute
    (brief §13) by shot class. These figures become the bid basis for the next project `[AR]`.
  - Do not "save" by skipping pre-generation review. PRE checks are the cheapest defects to fix `[AI]`.
- **Volatile knowledge:** prices, credit systems, resolution and duration tiers, queue speeds. Dated only `[AR]`.
- **Failure modes:** spending on final-quality renders of unapproved designs; unlimited retries; cost hidden in human
  review time `[HY]`.

#### 1.22 Reproducibility (seeds, determinism limits, model version pinning)

- **Descends from:** camera reports and lens data, lighting plots, "recipe" documentation in VFX (render settings),
  the colourist's saved grades `[AP]`.
- **What is new:** the same request may not give the same result. Even locally, PyTorch states that "Completely
  reproducible results are not guaranteed across PyTorch releases, individual commits, or different platforms", and
  CPU and GPU results may differ for the same seed `[VP; S-AN-42]`. Hosted services may not expose seeds and may update
  models behind a stable name `[HY]`.
- **Durable principles:**
  - **The output file is the asset.** Treat the recipe as documentation and a regeneration aid, not as a guarantee
    `[AR]`.
  - Record everything anyway: model identifier and version as reported, provider, date and time, all inputs
    (by content hash), all parameters, seed if available, and the output hash `[AR]`.
  - Expect "near-reproduction" at best: the same intent with comparable quality, not identical pixels. Plan approvals
    around that `[AR]`.
  - For long productions, pin model versions where the provider allows it. Otherwise plan for a model change mid-show:
    re-qualify identity references and look before resuming, as when a camera body or film stock changes `[AI]`.
- **Verification:** a regeneration test on a sample of shots when the toolchain changes ("camera test") `[AI]`.

#### 1.23 Asset versioning

- **Descends from:** VFX shot and asset versioning (versioned file names, submission and approval states), editorial
  change lists and EDLs, script revision colours `[PK]`, art department drawing revisions `[AP]`.
- **What is new:** the volume of variants. One shot may have dozens of candidates, each with its own recipe and
  lineage (keyframe → video → repaired region → upscale) `[AI]`.
- **Durable principles:**
  - Every asset has a stable ID, immutable versions, a status (WIP, submitted, approved, rejected, superseded) and
    lineage links to its inputs `[AR]`.
  - Approvals attach to an exact version, identified by content hash. "The approved shot" is never ambiguous `[AR]`.
  - Use non-destructive layering for scene data: OpenUSD composition lets downstream departments override without
    altering upstream work, and per-artist layers give an audit trail `[VP; S-AN-35]`.
  - Use shared vocabularies for interoperability: MovieLabs' Ontology for Media Creation models Participants, Tasks,
    Assets and Contexts and their relationships, in RDF and JSON schemas under CC BY 4.0 (v2.6, December 2024)
    `[VP; S-AN-47]`. FilmCrewCodex should align terms with OMC rather than invent new ones `[AR]`.
- **Failure modes:** approvals pointing at overwritten files; lost lineage, so nobody knows which reference produced
  an approved shot; canon references edited in place `[HY]`.

#### 1.24 Production provenance (C2PA / Content Credentials)

- **Descends from:** chain-of-title and clearance work (legal, E&O insurance), camera original custody, VFX vendor
  delivery manifests `[AP]`.
- **What is new:** cryptographically signed, machine-readable provenance at the asset level, and a regulatory
  requirement to mark synthetic content `[VP; S-AN-43, S-AN-58]`.
- **The standard (C2PA, durable concepts):** a manifest (a "Content Credential") consists of assertions, one claim and
  a claim signature tied to an X.509 credential. Ingredients record input assets. *Derived* assets (one modified
  input) are distinguished from *composed* assets (several ingredients). Hard bindings (cryptographic hashes) are
  distinguished from soft bindings (fingerprints or watermarks used to recover provenance after metadata is stripped),
  and "a soft binding shall not be used as a hard binding". Time-stamps keep manifests valid after certificate expiry.
  Validators check authenticity and well-formedness, not whether content is "good" `[VP; S-AN-43]`. The C2PA AI/ML
  guidance labels generative output with digital source type `trainedAlgorithmicMedia`, lets models carry their own
  credentials (base model and fine-tune data or LoRA as ingredients), allows the prompt as an `inputTo` ingredient, and
  defines training and data-mining permission assertions `[VP; S-AN-44]`. IPTC's vocabulary also includes
  `compositeWithTrainedAlgorithmicMedia` and `digitalCapture` among 20 terms `[VP; S-AN-46]` (definitions `[PK]`).
- **Version status (VOLATILE):** spec 2.2 inspected; the index lists 2.5 as latest `[VP; S-AN-45]`. ⟨upd GAP⟩ 2.5 is dated
  October 2026 (2.4 April 2026; 2.3 December 2025). 2.4 added the `c2pa.ai-disclosure` assertion (machine-readable AI
  transparency; `humanOversightLevel` complements `digitalSourceType`) and crJSON. 2.5 adds TTML/WebVTT embedding
  (relevant to subtitle provenance), the `c2pa.rendered` / `c2pa.reviewed` actions, live media and post-quantum
  signatures `[VP; S-GAP-25]`. The generation record (§7) could map onto `c2pa.ai-disclosure` plus `c2pa.reviewed`
  `[AR]`.
- **Durable principles:** provenance is captured *at creation* by the pipeline, not reconstructed later `[AR]`.
  Internal provenance (the full recipe and lineage, private) is distinguished from external provenance (the published
  Content Credential, which may redact) `[AI]`. MovieLabs' 2026 position names "Transparency & Provenance" (asset
  lineage, human and AI contributions) and "Security & Identity" (including AI agents) as foundations `[VP; S-AN-49]`.
- **Limits:** manifests can be stripped. Soft bindings help only if a copy is stored elsewhere `[VP; S-AN-43]`.
  Provenance tells you origin, not truth or quality `[VP; S-AN-43]`.

#### 1.25 Human approval workflows

- **Descends from:** the director's approval authority, dailies, the VFX review loop (submit → notes → new version →
  approved), producer sign-off on budget, legal clearance sign-off, and the delivery QC report `[AP]`.
- **What is new:** the volume of decisions, the risk of automation bias (accepting what the machine proposes), and
  contractual human-authority requirements: DGA 2023 treats GAI as not a person ⟨upd audit F-08: quote marks removed; wording not found in the cited page⟩, and GAI may not be used on creative
  elements without consultation with the director `[HY; S-AN-57 (snippet)]` ⟨upd audit F-22⟩. DGA 2026 reportedly strengthens directors'
  control over AI-generated footage `[VP; S-AN-56]`. ⟨upd GAP⟩ The primary DGA 2026 MOA text (dated 2026-06-09; ratified
  2026-06-25) renews Sideletter 33 to 2030-06-30 and confirms: GAI "does not constitute a person"; consultation on GAI
  for creative elements; Art. 7 "footage" includes GAI-made footage; on request the Director is told whether
  post-release editing will use GAI `[VP; S-GAP-19, S-GAP-20]`. Studio policy now sets comparable gates: Netflix's GenAI
  production guidance requires prior written approval for GenAI key creative elements and escalation plus written
  approval before GenAI elements reach final picture or sound `[VP; S-GAP-17]` ⟨upd GAP⟩.
- **Durable principles:**
  - **Approval authority comes from the role, not the tool.** An agent may recommend, check and prepare. A named human
    with the relevant authority approves creative decisions and consent-bearing uses `[AR]`.
  - **Approvals are scoped and recorded:** who, what (asset version hash), which aspect (identity, performance,
    framing, legal), when, and with what notes `[AR]`.
  - **Gate placement:** approvals at the cheapest point that settles the decision (design before still, still before
    motion, animatic before final render) `[AI]`.
  - **Independent review** is separate from generation (brief §10). Reviewers see the artifact and the approved intent,
    not the generator's reasoning `[AR]`.
- **Risks:** rubber-stamping at volume; approvals given on compressed proxies that hide defects; agents silently
  "improving" approved material `[HY]`.

---

## 2. Verification horizon matrix (summary)

| Topic | PRE (before generation) | SHOT (per generated clip) | SEQ (edited sequence only) |
|---|---|---|---|
| Identity | reference pack approved; costume state | face-ID per track; costume checklist | cumulative drift; match across angles |
| Performance | beat breakdown; reference take + rights | timing vs. driving take; gaze | arc; listening/reactions |
| Voice | consented dry reference; pronunciation | speaker sim; WER; loudness | perspective/room continuity; read variety |
| Interaction | blocking + eyeline map; contact choreography | identity per track (swaps); contact | eyeline match; contact-state continuity |
| Lip sync | locked audio; shot size | LSE offset (gross); human at close sizes | consistency across angles |
| Audio replacement | ADR cue list w/ reasons | sim/WER/room match | invisibility in context |
| Spatial | floor plan; landmarks; light map | landmark positions; horizon | screen direction; readable geography |
| Reconstruction | capture plan; needed angles | held-out view error; scale | — |
| 3D geometry / previs | units; animatic cut; coverage | overlay vs. control render | (animatic is a PRE-sequence check) |
| Camera/lens | lens package; DOF/FOV math | FOV/horizon estimate; focus target | lens progression |
| I2V / multi-shot | keyframe approved; shot list | first-frame fidelity; dynamics; consistency | cuttability; rhythm |
| Temporal | — | warping error + perceptual; flicker | cross-cut consistency |
| Physics | flag physical events; plan VFX | human vs. real reference; VLM screen | cause/effect across cuts |
| Permanence | prop state table | track + count + state | state across cuts |
| Compositing | deliverable spec | edges, grain, black level | grade continuity |
| Artifacts | — | automated screens → human checklist | — |
| Provenance | rights/consent records | manifest written | final deliverable credential |

`[AI]` — proposed allocation; aligns with brief §9 and §10.

---

## 3. Metrics catalogue — what each measures, and its limits

| Metric | Measures | Deterministic? | Known limits | Proposed use |
|---|---|---|---|---|
| Face-embedding cosine (ArcFace-class; FaceSim-Arc/-Cur) `[VP; S-AN-01, S-AN-09]` | face identity vs. reference | yes, given fixed model, detector and crop | thresholds model-specific; invariances may hide make-up/age/costume errors `[HY]`; weak on stylised/non-human `[HY]`; biometric data | gate (with calibrated threshold) + human review |
| Speaker-embedding cosine (ECAPA-class) `[VP; S-AN-07]` | voice timbre identity | yes | says nothing about acting; channel/room effects `[HY]` | gate + human |
| ASR WER `[PK]` | intelligibility vs. script | mostly | ASR bias on accents, names | signal |
| LSE-D / LSE-C (SyncNet) `[VP; S-AN-02]` | AV sync distance/confidence | yes | crop-sensitive; weak human correlation; gameable `[HY; S-AN-04, S-AN-05, S-AN-06 (snippet)]` ⟨upd audit F-22⟩ | gross-offset detector only |
| Flow warping error `[VP; S-AN-18]` | frame-to-frame stability | yes (given flow model) | blurred/static video scores well → pair with perceptual measure | signal |
| VBench per-dimension `[VP; S-AN-13, S-AN-14]` | 16 dims: subject/background consistency, flicker, smoothness, dynamic degree, aesthetic, imaging quality, objects, actions, colour, spatial relation, scene, styles, overall consistency | yes (fixed models) | static clips "cheat" consistency; consistency ↔ dynamics trade-off; aesthetic predictor ≠ cinematic taste `[AI]` | benchmark + per-shot signal |
| VBench++ I2V `[VP; S-AN-15]` | I2V fidelity, trustworthiness | yes | as above | model qualification |
| VBench-2.0 `[VP; S-AN-16]` | human fidelity, controllability, creativity, physics, commonsense | partly (VLM/LLM judges) | judge models drift/version | model qualification |
| EvalCrafter `[VP; S-AN-17]` | 17 metrics, human-weighted | partly | weights fit to its prompt set | model qualification |
| FVD `[VP; S-AN-11]` | distribution distance (sets) | yes | content-biased; insensitive to motion corruption `[VP; S-AN-12]`; not per-shot | pipeline comparison only |
| CLIPScore / CLIP sim `[VP; S-AN-27]` | coarse text/image alignment | yes | bag-of-words: relations, binding, order fail `[VP; S-AN-28]` | gross-mismatch flag |
| VideoPhy / PhyGenBench / Physics-IQ `[VP; S-AN-19, S-AN-20, S-AN-21]` | physical commonsense | human or VLM-judged | auto-judges imperfect; benchmark ≠ your shot | model qualification; risk classification |
| Object-permanence tracking (WCS-style) `[VP; S-AN-23]` | unexplained appear/vanish | yes (given tracker) | unvalidated proposal; tracker errors | signal |
| Real-vs-generated detectors `[VP; S-AN-29]` | origin guess | yes | poor cross-generator generalisation `[HY; S-AN-30 (snippet)]` ⟨upd audit F-22⟩ | not for provenance; use C2PA |

**Policy** `[AR]`: (1) No metric alone accepts a shot. Metrics can *reject* gross defects automatically, and humans
accept. (2) Thresholds are calibrated per project on approved shots and recorded with the metric model's version.
(3) Metric implementations and thresholds are **volatile references**, not core Skill content. (4) Per the brief §13,
LLM or VLM judges are never the only quality signal.

---

## 4. Legal, labour and ethics constraints (status as of 2026-11-24 — VOLATILE, re-verify before use)

| Instrument | Status found | Key provisions relevant to FilmCrewCodex | Label |
|---|---|---|---|
| **SAG-AFTRA 2023 TV/Theatrical** (expired 30 Jun 2026) | superseded | employment-based vs. independently created digital replicas; EBDR pay floor at what the performer would have earned; digital-alteration exemptions (cosmetic, timing, continuity, ratings); synthetic performers → notify union and bargain `[VP; S-AN-54]`. Project-specific consent with a reasonably specific description of the intended use; separate consent per additional project `[HY; S-AN-54 (snippet) search cluster: SAG-AFTRA explainer, Perkins Coie, CDT]` ⟨upd audit F-22⟩ | `[VP]`/`[HY]` |
| **SAG-AFTRA 2026 TV/Theatrical** (1 Jul 2026 – 30 Jun 2030; 91.4% yes) | in force | synthetic performers only where they bring "significant additional value" vs. a live actor *or* that actor's digital replica; arbitration; notice/bargaining; revised replica consent, payment, transfer, **security** requirements; minors' replicas restricted; "articulable business reason" for scans; no replica use to replace strikers | `[VP; S-AN-55, S-AN-56]` (some items `[HY (snippet)]`) |
| **WGA 2023 MBA / 2026 MBA** | in force | AI not a writer; AI output not literary material; company cannot require a writer to use AI; must disclose AI-generated materials given to writers; training reservation; 2026: written notice to the Guild when scripts are licensed to train commercial AI; ⟨upd GAP⟩ 2026 MOA (2026-04-04), Art. 72 ¶G: notice plus meet-to-discuss on GAI training licences (remuneration "if any"); semi-annual GAI meetings on request | `[VP; S-AN-53]`; 2026 MOA `[VP; S-GAP-23]` ⟨upd GAP⟩ |
| **DGA 2023 / 2026** | 2026 BA/FLTTA MOA (2026-06-09; term to 2030-06-30) **ratified 2026-06-25** (no % published) ⟨upd GAP⟩ | 2023: GAI is not a person (paraphrase, `[HY; S-AN-57 (snippet)]`; quote marks removed) ⟨upd audit F-08⟩; members' duties performed by persons; consultation before GAI use on creative elements. 2026: stronger director control over AI-generated footage; transparency on GAI use and training licences; employer-funded AI training. ⟨upd GAP⟩ Primary text: Sideletter 33 renewed and extended to 2030-06-30; GAI definition excludes "traditional AI" such as CGI/VFX; consultation; GAI is not a person; written notice of paid GAI training licences; employer-funded GAI skills programme (meet by 2026-09-30, operational by 2026-12-31); Art. 7 "footage" includes GAI footage; GAI disclosure on post-release editing (on request) | 2023 `[HY; S-AN-57 (snippet)]` ⟨upd audit F-22⟩; 2026 `[VP; S-GAP-19, S-GAP-20]` ⟨upd GAP⟩ (also S-AN-56) |
| **AMPAS, 99th Awards** (2026 releases) | announced May 2026; complete rules PDF (2026-05) read ⟨upd GAP⟩ | GAI and digital tools "neither help nor harm" a nomination (Rule Two §7, S-GAP-21) ⟨upd audit F-08: wording corrected to the rules PDF⟩; branches weigh human creative authorship; acting only for roles "demonstrably performed by humans with their consent"; screenplay must be human-authored; Academy may request info on AI use. ⟨upd GAP⟩ Confirmed in Rule Two §7 (branches weigh the degree to which "a human was at the heart" of creative authorship), acting and writing rules; **new:** the Cinematography branch may request disclosure of known gen-AI or other AI use in the cinematographer's own work | `[VP; S-GAP-21, S-GAP-22]` ⟨upd GAP⟩ (was `[HY; S-AN-61 (snippet)]` ⟨upd audit F-22⟩) |
| **Netflix GenAI production guidance** (studio policy) ⟨upd GAP⟩ | live, undated page (accessed 2026-11-24); VOLATILE | scope: owned live-action scripted productions; approved use cases only, new areas need written approval; vendor vetting by the producer; cleared inputs; no training on talent likeness/voice or third-party work without clearance; custom models only on the production's own or cleared material; key creative elements need meaningful human authorship and prior written approval; legal clearance for outputs resembling third-party IP; digital-replica consent and model scope limits; enterprise/secure tools; escalation and written approval before GenAI elements reach final picture or sound. The most concrete studio-level operating policy found; maps onto the T0–T5 policy (§6) and the approval workflow (§1.25) | `[VP; S-GAP-17]` ⟨upd GAP⟩ |
| **EU AI Act Art. 50** | applies 2 Aug 2026 | 50(2) providers mark synthetic outputs machine-readably; 50(4) deployers disclose deep fakes — for evidently artistic/creative/fictional works, disclosure limited to noting the content exists without hampering enjoyment | `[VP; S-AN-58]` |
| **Digital Omnibus** | published Jul 2026 (reported) | 50(2) grace to 2 Dec 2026 only for systems already on the market before 2 Aug 2026 | `[HY; S-AN-59 (snippet)]` ⟨upd audit F-22⟩ |
| **EU Code of Practice on marking & labelling** | final, 10 Jun 2026; voluntary | providers' marking/detection; deployers' deep-fake labelling; EU icons | `[VP; S-AN-60]` |
| **US Copyright Office Part 2** (29 Jan 2025) | guidance | human authorship required; prompts alone insufficient; human expression perceptible in output and creative selection/arrangement/modification protectable | `[VP; S-AN-62]` |
| **Tennessee ELVIS Act** (1 Jul 2024) | in force | voice added to publicity rights; liability for replication tools | `[HY; S-AN-63 (snippet)]` ⟨upd audit F-22⟩ |
| **NO FAKES Act** | bill (S.4591/H.R.8915), committee-advanced Jun 2026 | federal voice/likeness right; notice-and-takedown | `[HY; S-AN-64 (snippet)]` ⟨upd audit F-22⟩ |

**Derived requirements for FilmCrewCodex** `[AR]`:
1. **Consent is a hard precondition (PRE gate)** for any real person's likeness or voice. Record scope (project, use,
   alteration type, languages, duration, post-mortem terms) and check each use against it.
2. **Human authorship trail.** Record the human creative decisions (selection, arrangement, modification, direction)
   per asset. This supports copyright registration `[VP; S-AN-62]`, awards eligibility `[VP; S-GAP-21]` ⟨upd GAP⟩ and
   guild consultation duties.
3. **Labelling plan** per release territory (EU Art. 50(4) for deep-fake content; artistic-work carve-out applies to
   *how*, not *whether*) `[VP; S-AN-58]`.
4. **Security of replica assets** (identity packs, voice models, embeddings) as sensitive data. The 2026 SAG-AFTRA
   terms reportedly add security requirements `[VP; S-AN-56]`.
5. **Not legal advice.** Skills must route these questions to a human with legal responsibility and must not decide
   them.

Ethics beyond law `[AP/AI]`: do not imitate identifiable living people without consent, even where the law is
unclear; do not use deceased performers' likeness without estate consent; avoid training or conditioning on
crew members' work without permission. Under the C2PA training and data-mining assertions, rights holders can state
permissions `[VP; S-AN-44]`.

---

## 5. (a) Genuinely new professional competencies `[AI]` (proposals — not existing job titles)

Observed real-world signals: an "AI technical director" credit appeared in VFX credits on *Secret Invasion* (2023)
`[HY; S-AN-66 (snippet)]` ⟨upd audit F-22⟩. ScreenSkills (UK) publishes "AI skills" guidance per traditional role, which suggests AI
competence is being added to existing roles rather than only creating new ones `[HY; S-AN-66 (snippet)]` ⟨upd audit F-22⟩. Virtual
production already established roles such as the virtual art department (VAD) `[PK]`. The DGA 2026 agreement funds AI
skills training for directors `[VP; S-AN-56]`. No standard AI job taxonomy was found `[OQ]`.

| # | Proposed competency `[AI]` | Closest traditional ancestor | Core of the new competency |
|---|---|---|---|
| 1 | **Generation Supervisor** (AI shot supervisor) | VFX supervisor | owns the generation plan per shot: operation choice, risk class, attempt budget, repair ladder; signs off technical acceptability |
| 2 | **Canon & Reference Librarian** | script supervisor + art dept. coordinator + asset manager | builds, versions and guards identity, environment and prop reference packs; owns reference roles and approval status |
| 3 | **Likeness & Consent Steward** | clearance coordinator + casting/legal liaison | manages consent scopes for faces and voices, checks each use against scope, keeps replica assets secure |
| 4 | **Generative Continuity Analyst** | script supervisor | runs cross-shot identity matrices, prop state and spatial landmark checks with metrics plus eye; reports defects in a continuity taxonomy |
| 5 | **Virtual Camera & Optics TD** | camera assistant + layout artist | keeps lens, sensor, DOF and FOV parity between previs, control renders and generated output; resolves unit and sensor interchange |
| 6 | **Synthetic Performance Director** | director/acting coach + animation supervisor | directs driving performances and voice reads for synthetic rendering; judges acting quality in generated output |
| 7 | **Generative QC Analyst** | technical QC operator + VFX dailies reviewer | runs and calibrates artifact screens; frame-level review; separates objective defects from creative notes |
| 8 | **Provenance & Pipeline TD** | pipeline TD + post supervisor | captures recipes, lineage and Content Credentials at creation; version and approval binding by hash |
| 9 | **Model Qualification Lead** | camera/film-stock test lead (the "camera test") | qualifies models per project on a fixed test set (identity, look, physics classes); re-qualifies on model change; maintains dated capability cards |
| 10 | **Generation Producer** | line producer / VFX producer | budgets attempts and credits by shot class; tracks cost per accepted shot and per finished minute |

These are *competencies* (Skills may bundle several). In small teams one person holds many `[AR]`.

---

## 6. (b) Durable-vs-volatile knowledge policy `[AR]`

**Test for any statement:** *"Would this still be true if every current model and provider were replaced next
month?"* Yes → durable. No → volatile.

| Tier | Content | Where it lives | Change control |
|---|---|---|---|
| T0 — Cinematic principles | storytelling, staging, optics, continuity, performance, sound, editing | core Skills | changes only with new professional evidence |
| T1 — AI-native durable principles | e.g. "lock identity before motion", "output file is the asset", "metrics reject, humans accept", repair ladder, PRE/SHOT/SEQ | core Skills | reviewed per FilmCrewCodex release |
| T2 — Operation vocabulary & verification methods | §7 vocabulary; what to check and how in method terms (e.g. "face-embedding similarity to reference") | core Skills (versioned schema) | semantic-versioned |
| T3 — Metric implementations & calibrated thresholds | specific embedding models, flow models, VLM judges, numeric thresholds | dated reference files outside core Skills; project calibration files | every entry carries `as_of`, source, metric-model version, `review_by` |
| T4 — Provider/model capability cards | supported operations, limits, known failure patterns, prices | separate dated "capability cards" (e.g. `references/volatile/providers/<provider>-<model>-<YYYY-MM-DD>.md`) or in the OpenMontage layer | `as_of` + `expires` (default ≤ 90 days `[HY]`); stale cards flagged, never silently used |
| T5 — Recipes and prompts | concrete prompts, parameters, seeds | project layer (per film) | belongs to the project, not to FilmCrewCodex |

**Rules:**
1. Core Skills name *operations* and *capability classes*, never products or models.
2. A model limitation goes into T4 as an observed, dated fact. It never goes into T0–T1 as a standard. Write "as of
   2026-11, model X tends to stall motion in I2V", not "keep shots static".
3. A workaround is not a quality standard. If a workaround lowers the cinematic bar (e.g. avoiding two-character
   interaction), it is logged as a creative compromise approved by the responsible human.
4. Benchmark numbers (e.g. VideoPhy's 39.6%) are cited only in T3/T4 or research docs with dates, never as rules.
5. Deprecation: when a capability card expires, Skills fall back to method-level guidance (T2) and require
   re-qualification (competency #9).
6. Every volatile reference records the source and access date, following this research's source-log discipline.

---

## 7. (c) Provider-independent vocabulary for generation operations `[AR]`

Every operation is defined by **inputs (with declared roles)**, **output**, **what is held fixed**, **typical failure
modes**, and **verification hooks**. Product features are mapped to these names only in T4 capability cards.

**Reference roles** (used by any operation): `identity`, `costume`, `environment`, `layout` (composition or blocking),
`style` (look), `lighting`, `colour`, `motion` (driving performance), `camera` (path or lens), `audio-voice`,
`audio-timing`.

| Operation ID | Name | Inputs → Output | Held fixed / controlled | Main checks |
|---|---|---|---|---|
| `still.compose` | Text-to-still | brief → image | nothing but text | intent match (human), artifacts |
| `still.ref` | Reference-conditioned still | brief + role-tagged refs → image | identity / style / layout per role | per-role fidelity (1.14), identity sim |
| `still.edit` | Instructed still edit | image + instruction → image | everything not named | diff confined to instructed change |
| `still.region` | Region regenerate (inpaint) | image + mask + brief → image | outside mask | seam, lighting match |
| `still.extend` | Canvas extend (outpaint) | image + new frame bounds → image | original pixels | perspective/horizon continuity |
| `video.compose` | Text-to-video | brief → clip | — | all SHOT checks |
| `video.from-key` | Keyframe-to-video (first frame) | approved still + action/camera brief → clip | first frame | first-frame fidelity, dynamics, identity over time |
| `video.between-keys` | Keyframe interpolation | start (+ mid) + end stills → clip | key poses | arrival on end key, path plausibility |
| `video.ref` | Reference-conditioned video | brief + role refs (no fixed frame) → clip | identity / style per role | identity per track, role leakage |
| `video.guided` | Structure-guided render | control signals (depth / pose / edges / camera path from previs) + refs → clip | geometry, blocking, camera | overlay vs. control render, lens parity |
| `video.motion-transfer` | Performance transfer | driving clip + target identity → clip | timing / pose of driver | identity leakage from driver (1.2), timing |
| `video.restyle` | Video-to-video restyle | clip + style refs → clip | motion, structure | temporal stability, structure preserved |
| `video.region` | Spatio-temporal region regenerate | clip + mask track + brief → clip | outside mask / time window | seam over time, flicker at mask edge |
| `video.extend` | Temporal extend (forward/backward) | clip + brief → longer clip | existing frames | continuity at join, drift after join |
| `video.multishot` | Multi-shot sequence | shot list + refs → set of shots | entities across shots | cross-shot identity matrix, coverage variety |
| `video.retime` | Frame interpolation / retime | clip + target rate/speed → clip | content | interpolation artifacts |
| `image.enhance` / `video.enhance` | Upscale / restore | asset → higher-res asset | content (in principle) | hallucinated detail, identity shift |
| `audio.speak` | Voice synthesis (TTS) | text + voice ref + direction → speech | voice identity | speaker sim, WER, prosody (human) |
| `audio.revoice` | Speech-to-speech conversion | human read + voice ref → speech | performance timing/prosody | speaker sim, artifacting |
| `av.lipsync` | Visual re-sync | clip + audio → clip | everything but mouth region | LSE offset (gross), mouth artifacts, identity |
| `audio.dub` | Cross-language dub | speech + target language (+ voice ref) → speech | voice identity | consent scope (language), WER, sync |
| `audio.design` | SFX / ambience / music generation | brief (+ picture) → audio | — | sync to picture, licensing |
| `scene.reconstruct` | Environment reconstruction | posed captures → 3D scene (mesh / radiance field / splats) | captured geometry | held-out view error, scale |
| `asset.3d` | 3D asset generation | brief / images → 3D asset | — | topology, scale, turnaround review |
| `analyze.*` | Non-generative measurements | asset → report (identity sim, sync, flow error, detection, FOV estimate) | — | metric model version recorded |

**Common attributes for every operation call** (the "generation record") `[AR]`: operation ID; asset IDs and versions
of all inputs with roles; brief text; parameters; provider and model as reported (T4 pointer); seed if any; timestamp;
cost; output hash; parent version; reviewer decisions. These map onto C2PA ingredients and actions for external
provenance `[VP; S-AN-43, S-AN-44]` and onto OMC Assets/Tasks/Participants for internal workflow
`[VP; S-AN-47]` (mapping detail `[OQ]`).

---

## 8. Industry bodies and standards — what they offer FilmCrewCodex

| Body / standard | What was found | Relevance | Label |
|---|---|---|---|
| **MovieLabs 2030 Vision** | 2019 paper with 10 principles: cloud, zero-trust security, software-defined workflows; no AI/provenance content on landing page | architecture context for asset-centric pipelines | `[VP; S-AN-48]` (principle details `[PK]`) |
| **MovieLabs OMC** | v2.6 (Dec 2024) with Audio Workflows and CG Assets; Participants/Tasks/Assets/Contexts; RDF+JSON; CC BY 4.0 | shared vocabulary for assets, tasks, versions | `[VP; S-AN-47]` |
| **MovieLabs AI post (Jul 2026)** | four focus areas: Metadata & Context; Transparency & Provenance; Security & Identity (incl. AI agents); Change Management; no tools, no policy | provenance and agent identity are industry-recognised needs | `[VP; S-AN-49]` |
| **OpenUSD** | composition arcs; non-destructive layers; audit trail; UsdGeomCamera physical attributes and units | scene description and camera interchange for previs → generation | `[VP; S-AN-35, S-AN-36]` |
| **C2PA / Content Credentials** | spec 2.2 inspected, 2.5 latest (2.5 = October 2026; 2.4 added `c2pa.ai-disclosure`) ⟨upd GAP⟩; AI/ML guidance | external provenance format | `[VP; S-AN-43–45]`; versions `[VP; S-GAP-25]` ⟨upd GAP⟩ |
| **ETC@USC** | "The Bends" generated short: consistency central; 3D blocking + structure control + custom adapter; 8-bit footage needed restoration for theatrical/35 mm; co-authors SMPTE AI report | practitioner evidence for previs-guided generation | `[HY; S-AN-51 (snippet)]` ⟨upd audit F-22⟩; SMPTE `[VP; S-AN-50]` |
| **SMPTE** | Engineering Report on AI and the Media (with EBU, ETC), updated Dec 2025 (MCP, security, open source, ISO/IEC 42001) | standards landscape; must be read in Phase 2 | `[VP; S-AN-50]`; report ID **ER 1011:2025 "Artificial Intelligence and Media"** (comprehensive revision of ER 1010:2023) confirmed on SMPTE's downloads page `[VP; S-GAP-26]` ⟨upd GAP⟩ (contents still IDENTIFIED) |
| **VES** | no formal AI best-practice document found; webinars on legalities, applications, vendor software | gap; VES Handbook remains the traditional VFX baseline | `[VP; S-AN-52]` |
| **AMPAS** | 99th rules on human authorship and consent; Cinematography branch may request AI-use disclosure ⟨upd GAP⟩ | defines the "human at the heart" expectation | `[VP; S-GAP-21, S-GAP-22]` ⟨upd GAP⟩ (was `[HY; S-AN-61 (snippet)]` ⟨upd audit F-22⟩) |

---

## 9. Gaps, open questions and coverage

**Open questions** `[OQ]`:
1. No validated automatic metric for acting quality, vocal performance, or "does this shot cut".
2. No standard metric for cross-shot spatial consistency. SfM-registration-based checks need testing.
3. Calibrating identity thresholds for stylised and non-human characters.
4. How the 2026 SAG-AFTRA terms treat performance-reference libraries used as driving input for other characters. The
   2026 contract text was not accessed.
5. Mapping the generation record onto OMC classes and C2PA assertions in detail.
6. Whether VLM judges (VideoCon-Physics, PhyGenEval, VBench-2.0) remain stable across judge-model versions. Their
   reproducibility is unknown.
7. Detection of generated content in mixed pipelines (composites with `compositeWithTrainedAlgorithmicMedia`).

**Source gaps (to fill in Phase 2):** SAG-AFTRA's own 2023 and 2026 contract texts (403 / not found); DGA official
2026 text; oscars.org rule text; the SMPTE ER full text; the ETC "The Bends" article in full; ASC Manual and AC
practice for DOF/CoC (Wikipedia was used here); VES Handbook (previs and techvis definitions); EUR-Lex consolidated AI
Act and the Omnibus; C2PA 2.5; full papers (not only abstracts) for the multi-shot and permanence benchmarks. ⟨upd GAP⟩ Since read by the GAP workstream: the
DGA 2026 MOA text (S-GAP-19), the oscars.org 99th rules (S-GAP-21), C2PA 2.5 version history and AI Disclosure section
(S-GAP-25), the SMPTE ER 1011:2025 listing (S-GAP-26) and Netflix's GenAI guidance (S-GAP-17). Still inaccessible:
SAG-AFTRA texts (403), ETC "The Bends" (connection refused), the SMPTE ER full text.

**Coverage matrix:**

| Topic | Traditional ancestry | AI research | Metrics | Legal | Confidence |
|---|---|---|---|---|---|
| Identity | AP | VP (S-AN-09, -10) | VP | VP/HY | medium-high |
| Performance library | AP/PK | VP (S-AN-04, -10) | OQ | OQ | low-medium |
| Voice | AP | VP (S-AN-08) | VP (model) / AI (use) | HY | medium |
| Spatial | AP | HY | OQ | — | low-medium |
| Reconstruction | AP/PK | VP (S-AN-31–33) | PK | PK | medium |
| 3D geometry / previs | VP (S-AN-39) | HY (S-AN-51) | AI | — | medium |
| Camera/lens | VP (S-AN-34, -36–38) | HY | AI | — | high (optics) |
| I2V / multi-shot / reference | AP | VP/HY | VP | — | medium |
| Temporal | AP | VP | VP | — | high |
| Physics | AP | VP (S-AN-19–22) | VP | — | high |
| Interaction | AP | VP (S-AN-28, indirect) | HY | PK | low-medium |
| Permanence | AP | VP/HY | VP (proposal) | — | medium |
| Lip sync / ADR | VP (S-AN-40) | VP | VP + HY caveats | VP/HY | medium-high |
| Compositing | AP/PK | HY | PK | — | medium |
| Artifact detection | AP | VP/HY | VP/HY | — | medium |
| Repair / cost | AP | AI | AI | — | medium (proposal) |
| Reproducibility | AP | VP (S-AN-42) | — | — | high |
| Versioning / provenance | AP/PK | VP (S-AN-35, -43–47) | — | VP | high |
| Approval workflows | AP | AI | — | VP/HY | medium |
