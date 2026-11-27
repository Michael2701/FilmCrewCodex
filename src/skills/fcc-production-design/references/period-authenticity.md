# Period and cultural authenticity (CK-40 in production design)

**Contents:** 1 What the method is · 2 Research pack · 3 Anachronism lists · 4 Expert routing · 5 Departures ·
6 Generative risks · 7 Evidence limits

## 1 What the method is
FilmCrewCodex supplies the *method*; the period, place and look are project canon `[P1:15 §8; CK-40]`. Authenticity is
a creative judgement, not reproduction: on *Barry Lyndon* period illumination and paintings were researched and real
houses used, yet the cinematographer lit more from the side than the paintings did `[VP; S-CK-29]`. The set decorator
acts as "guardian of the period" `[VP; S-P3-PD-04]`. A model may raise questions; it may not certify (CK-40.J1).

## 2 Research pack (`assets/templates/period-research-pack.md`)
Per period/locale: scope (years, region, class, urban/rural), primary sources (photographs, inventories, plans,
catalogues, museum collections), secondary sources, what each source is good for (geometry, material, wear, use),
dated items (when an object type appeared/disappeared locally), open questions with the expert who can answer, and
rights notes. Record the source id against every dimension it supports (`dimension_source.ref`).

## 3 Anachronism lists (CK-40.M1 input)
- **Deny list**: materials, objects, typefaces, fixtures, signage, plants, vehicles, power/telecom features absent in
  the period/locale (e.g. moulded plastics before their local availability, zips on early garments, modern switch
  plates, double glazing).
- **Allow list**: verified period items with references.
- **Uncertain**: items needing an expert; never resolved by a model's confidence.
Run the lists against the world bible, props list, dressing and every approval render.

## 4 Expert routing
Questions that need a historian, a cultural consultant from the depicted community, an architectural historian or a
dialect coach go to a human through fcc-review as `CK-40.J1` items: the question, the evidence, the options, what the
production does meanwhile. Consult early (story stage), not only for dressing `[AP; S-CK-38 (snippet, PR-heavy)]`.
Represented communities are not a set-dressing problem: stereotype risk is an F1-class concern for review, not taste.

## 5 Departures
A deliberate anachronism or stylisation is declared in canon with scope and reason (CK-40 intentional departure):
e.g. "colour palette heightened beyond period dyes" or "modern music only". Everything outside the declared scope stays
faithful; a stylisation never licenses stereotypes.

## 6 Generative risks `[AI]`
Training priors put modern objects into period scenes (plastics, signage typography, power lines), homogenise
"generic historical" interiors, garble period text, and mix regional architecture; cultures under-represented in
training data get the worst of it `[CK-40 violation signatures]`. Countermeasures: geometry and hero objects come from
the approved environment, not from text; hero text is a supplied asset; every approval render is screened against the
deny list; uncertain items go to the expert.

## 7 Evidence limits
CK-40 is thinly sourced (grade P). No guild or institute guideline on cultural consultation was inspected; the
production-design textbooks (LoBrutto, Ettedgui) are IDENTIFIED only `[S-PR1-53, S-PR1-54]`. Treat the method as
professional synthesis `[PK/AR]`, not verified standard practice.
