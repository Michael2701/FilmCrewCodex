# Perspective and ambience

**Contents:** Perspective defaults · Intelligibility trade-off · Pan and off-screen direction · Ambience beds ·
Layers and density · Continuity across cuts · Generated sound · Checks

## Perspective defaults (CK-37)
Sound perspective is built from level, timbre, reverberation and spatial position, and normally matches camera
distance and the visible acoustic `[VP; S-CK-28]`. Defaults `[AP]`, to be judged per scene:

| Shot scale | Effects and Foley | Reverb / direct-to-reverberant | Note |
|---|---|---|---|
| Close, insert | full presence, detail (cloth, breath of object) | low reverb, high direct share | intimate, tactile |
| Medium | moderate detail | room audible | default for interaction |
| Wide, long | detail drops, the room dominates | high reverb share | footsteps carry the space |
| Subjective | what the character hears | free | declared (CK-37 exception) |

Space type sets the reverb character: small hard rooms (bathroom, stairwell) bright and short-to-medium; furnished
rooms dull; large halls long; exteriors little reverb, more distance cues `[PK]`. "Worldizing" (re-recording through
a real space) is the professional method to match an acoustic `[VP; S-CK-31]`.

## Intelligibility trade-off
Classical practice often kept dialogue close and clear in wide shots, sacrificing literal perspective
`[VP; S-CK-28]`. Dialogue is usually centred; audiences localise speech by the image `[VP; S-CK-31]`. So: dialogue
perspective is gentle; effects perspective follows the picture more literally. A canon rule ("dialogue always close")
is a declared departure and makes CK-37.M1 information.

## Pan and off-screen direction
Pan follows the source's world position relative to the current camera, not a fixed side: when the camera reverses,
the off-screen door moves to the other side with it (CK-16 screen direction). Write `perspective.position` as a world id;
the mixer derives the pan from the camera spec. Off-screen sources keep direction across cuts unless declared
(CK-37.D1).

## Ambience beds (CK-38)
- One bed per space and story time (`ambience[{id, space, time, units}]`), running continuously under all its cuts;
  room tone underneath everything `[VP; S-CK-31]`. A continuous ambience smooths picture cuts and contributes to edit
  blindness `[VP; S-CK-28]` `[PK]`.
- Build in layers spread across the spectrum: air/room tone, environmental texture (traffic, wind, radiator),
  offscreen life (neighbours, street voices), period markers (CK-40 via canon) `[VP; S-CK-31]`.
- Place and period: the bed must agree with canon (no modern traffic in a 1957 courthouse; winter, no insects).
- Transitions are decisions: hard with the cut, pre-lap, sound bridge across scenes, or a drop-out on a story moment
  (CK-38 exceptions). A drop-out caused by a clip boundary is a defect.

## Layers and density
Murch: beyond about two-and-a-half sources of the same kind, listeners hear a group; about five layers remain
trackable if spread from "encoded" (speech) to "embodied" (music) `[VP; S-CK-31]`; as a perceptual law it is `[HY]`.
Use it to avoid "logjams": at a key line, thin the bed and effects rather than raising dialogue.

## Generated sound
Generated clips arrive with short, clip-local beds; generated ambience tends to be generic and can contradict the
visible place, time or weather; synthetic sound is dry and close regardless of shot; audio and video often come from
separate generators with no shared spatial model (CK-37/38 [AI]). Default: mute or duck clip-embedded beds, lay the
scene bed, add perspective in the mix. Generated SFX (`generation.audio.sfx`) carry provenance and are cleared by
fcc-provenance-consent.

## Checks
CK-37.D1 pan vs position · CK-37.M1 level/reverb vs shot scale and space · CK-37.J1 trade-off · CK-38.D1 noise-floor
and spectrum discontinuity at cuts, loops · CK-38.D2 coverage · CK-38.M1 event tagging vs scene description ·
CK-38.E1 cuts read smoothly, drop-outs on story moments · CK-38.J1 design quality and density.
