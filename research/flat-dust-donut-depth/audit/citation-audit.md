# Citation audit: Dust-Donut Depth

Audited an earlier single-file draft of this research. **Status: RESOLVED** for all six suggested fixes and the three omissions, applied in [../analysis.md](../analysis.md) and [../references/](../references/); the "Two other users" claim became "one other user", the diffuse-light quote became "may not reveal smaller particles", the unidirectional claim became "looked to be fine", the 20 mm placement is marked as inference, and the sharkmelley dissent, the illumination-difference reply and mirror flop are now cited.

Scope: every bracketed-citation sentence checked against the fetched source text only. The Observation table is skipped except its [3] line. Source numbering: [1] = cloudynights p1+p2, [2] = diffractionlimited, [3] = pixinsight, [4] = openphotographyforums, [5] = imatest.

Verdict: no outright fabrication, and every quote mark is verbatim. There are 2 overstatements (items 2 and 12) and 2 inferences presented as sourced facts (items 1 and 9). Fix those four first.

## Per-sentence results

| # | Doc location | Cite | Verdict | Evidence / issue |
|---|---|---|---|---|
| 1 | Summary 1: "out-of-focus shadow of a particle some millimetres in front of the sensor" | [3] | PARTIAL | [3] never says "out-of-focus shadow". It only gives the distance formula and 15.5 mm / 7.5-8 mm examples. The idea is general knowledge, not sourced. |
| 1b | Summary 1: `D = P x d x f` (distance = width px x pixel size x focal ratio) | [3] | SUPPORTED | WillB: "D=Pdf, where D = the distance from the sensor to the dust mote, P = the width of the dust donut in pixels, d = the width of a single pixel in metres and f = the focal ratio". The doc's "its diameter is set by..." is the formula inverted, which is fine. |
| 2 | Summary 2: position mismatch gives an "embossed" bright/dark pair | [1] | SUPPORTED | Borodog: "The flat is both over-correcting (bright) and under-correcting (dark). That means that the dust moved". sharkmelley: "embossed appearance ... lateral displacement". |
| 2b | Summary 2: depth mismatch gives a plain bright/dark ring at the original position; a flat removes a donut only with same position AND same depth | [1] | PARTIAL / OVERSTATED | [1] has no statement that a depth mismatch gives a plain ring. Linwood only asks "Or different contrast levels?" and later says "it's a matter of over/under correction specifically". sharkmelley rebuts that directly: "it's not a matter of over/under correction but instead ... lateral displacement" and "over/under exposure has nothing to do with the embossed appearance". The depth-mismatch mechanism is the doc's inference, supported only by Linwood's fix (halving the exposure). The thread contradicts it and the doc does not say so. |
| 3 | Summary 3: shadow is a penumbra diluted by oblique light; light reaching the shadowed area by another route fills it in | [4] | SUPPORTED | Kerr: "the 'shadow' of the dust spot is ... a penumbra. The larger the aperture ... the more 'diluted' the shadow is by the oblique light." Also: "the area behind the dust spot is filled in by oblique light". |
| 3b | Summary 3: "Anything that changes the angular or spectral make-up of the light ... can change donut depth" | [4] | NOT FOUND (extrapolation) | [4] covers aperture, i.e. angular geometry only. "Spectral" has no support in [4], and no source ties spectrum to donut depth. The doc admits this later in mechanism 3, but the Summary states it as a fact. |
| 4 | Summary 4: C11 + EFW, panel flats, green only, stable over a month, cured by halving green flat exposure | [1] | SUPPORTED | #1: "C11, ASI6200, EFW", "Spike-a-Flat panel", "Only green is affected". #4: "The dust donuts have not moved in over a month". #38: "I cut the green flat exposure in half, and the ring disappears from the stack." |
| 4b | Summary 4: explanation was a dim reflection/refraction pattern visible at longer exposure; poster called it unexplained | [1] | SUPPORTED | #38: "If I had to GUESS, ... green has some kind of reflection or refraction pattern ... Something fairly dim, but that becomes visible at longer exposure." #38: "I can't explain it, but I'm going to use it." It is a guess, which the doc conveys. |
| 5 | Summary 5: spectral mismatch of flat source vs night sky plus stray light is a separate documented reason flats fail | [2] | SUPPORTED | "The stray light problem would actually flat field out fine IF the flat field light source were exactly the same spectrum as the night sky. However, this is not the case." |
| T | Table: "540 x 3.76 um x 10 = about 20 mm [3]" | [3] | SUPPORTED (formula) / PARTIAL (placement) | Arithmetic: 540 x 3.76e-6 x 10 = 20.3 mm, correct. [3] does not say 20 mm "places it in the filter-wheel region". WillB's 15.5 mm is read as "dust on the filters, not on the camera window". hxnduke's 7.5-8 mm is read as possibly the sensor glass. So the placement is analogy from [3], not stated. |
| 6 | Mech 1: thread describes same symptom on C11 with EFW: green donuts in flats, weak in lights, same position | [1] | SUPPORTED | #1, #4. Note that #29/#31 show the donuts are visible in uncalibrated lights with enhancement, so "weak" is fair. |
| 7 | Mech 1: "Two other users on the thread reported related behaviour with other wheels or telescopes" | [1] | PARTIAL / OVERSTATED | Only pyrasanth reports the same issue (#5 "ASI6200 on the C14 edge ... exactly the issue", and #17 FLI wheel; one person). Peter in Reno (#27) says flat/light mote differences are "perfectly normal", which is not the same behaviour. Two users cannot be confirmed. Reword to "one other user". |
| 8 | Mech 1: reply suggested panel too bright; light "bounces around and produces a secondary shadow on some filters" | [1] | SUPPORTED | #5: "if a panel is too bright the light bounces around and produces a secondary shadow on some filters". The quote is verbatim. |
| 9 | Mech 1: OP halved green flat exposure; ring gone from calibrated stack, remained at lower contrast in the flat | [1] | SUPPORTED | #38: "It is still present (but less contrast) in the flat." |
| 10 | Mech 1: poster wrote "not consistent with how I understand the flat to operate" because absolute signal should not matter if neither end clipped | [1] | SUPPORTED | #38: "This is not consistent with how I understand the flat to operate -- its absolute DN should not matter so long as neither end is clipped". The quote is verbatim. |
| 11 | Mech 2: smaller source casts smaller, higher-contrast shadow; larger aperture gives a penumbra "diluted" by oblique light | [4] | SUPPORTED | Kerr: "smaller light source will cast a smaller (but 'darker') shadow" and "smaller in diameter but will have much greater contrast". "diluted" is verbatim. |
| 12 | Mech 2: sensor-testing vendor states collimated light reveals dust that diffuse light does not | [5] | PARTIAL / OVERSTATED | [5]: "Diffuse light **may not** reveal smaller particles on a bare sensor". Collimated light is "particularly useful". The doc turns "may not ... smaller particles" into an absolute. [5] is also about a bare sensor with no lens, not a telescope. |
| 13 | Mech 2: "By the same logic ... different depth. The sources are qualitative" | none | UNSOURCED INFERENCE | Marked as inference by the wording. OK. |
| 14 | Mech 3: flat from a source with a different spectrum than the night sky will not correct stray light | [2] | SUPPORTED | Same line as item 5. |
| 15 | Mech 3: night sky has about half its brightness above 700 nm at a dark site | [2] | SUPPORTED | "the sky has about half its brightness, for a dark site, above 7000 Angstroms" (7000 A = 700 nm). |
| 16 | Mech 3: twilight is "a deep blue weighted spectrum" and "a poor match to the night sky" | [2] | SUPPORTED | "it is a deep blue weighted spectrum ... It is a poor match to the night sky." Both quotes are verbatim. |
| 17 | Mech 3: most filters leak some infrared | [2] | SUPPORTED | "most filters have some IR leakage". |
| 18 | Mech 3: recommends painting reflective black surfaces with flat, low-IR-reflectivity paint and matching flat source spectrum to sky | [2] | SUPPORTED | "paint your interior surfaces"; "flat, and has about 10% reflectivity in the IR"; "use a light source ... similar in spectral shape to the night sky". |
| 19 | Mech 3: "explains low-frequency gradients; ... no source reviewed ties it to dust shadows" | none | OK | [2] discusses gradients, hot spots and vignetting look-alikes. It never ties spectrum to dust shadows (one "dust glob" mention only). The claim is a fair negative. |
| 20 | Mech 4: several replies in [1] and [3] attribute symptom to lateral movement incl. bidirectional wheel repeatability, loose unmounted filters, uneven loading | [1],[3] | SUPPORTED | [1]: sharkmelley #6/#37, Dereksc #13, rgsalinger #15 (reversible wheel). [3]: pfile (one-direction), WillB (unmounted filters loose; partly-populated wheel bunching). |
| 21 | Mech 4: "One poster confirmed that switching an EFW to unidirectional mode cured it [3]" | [3] | PARTIAL / OVERSTATED | hxnduke: "When I set the mode to unidirectional, things looked to be fine. So moving forward, I'll make sure..." This is a one-day test with a tentative "looked to be fine", not a confirmed cure. Also, in [1] Linwood's wheel was already unidirectional (#16: "I also have mine set to move in one direction") yet the symptom persisted. The doc leaves this out, and it is relevant to the counter-explanation. |
| 22 | Mech 4: "These explain an embossed ring, not a flat-sign ring" | none | INFERENCE | Consistent with sharkmelley. Contradicted by Borodog (#10), who reads over/under-correction as dust movement. Omitted dissent. |
| 23 | Limitations: single forum thread from 2022, different telescope and sensor | [1] | SUPPORTED | Posted March 26, 2022; C11 + ASI6200. |
| 24 | Limitations: Cloudy Nights cannot be fetched by automated clients, read via browser | none | SUPPORTED by file header | "Status: OK (via headed Chrome CDP; site blocks fetch service)". |

## Quote-mark check

All quoted strings are verbatim in their sources: "bounces around and produces a secondary shadow on some filters", "not consistent with how I understand the flat to operate", "diluted", "a deep blue weighted spectrum", "a poor match to the night sky" and "embossed". No misquotes.

## Uncited statements that read as sourced fact

- Summary 3, last sentence ("angular or spectral make-up ... can change donut depth"): see item 3b.
- Summary 1: "out-of-focus shadow of a particle some millimetres in front of the sensor": general optics knowledge, no source.
- Table (the [3] line): "which places it in the filter-wheel region, not on the sensor window": see the T row.
- Mech 1: "Status: a single case ... cheap to test": the doc's own judgement, fine.
- Mech 4: "first thing to rule out on a new rig": recommendation, fine.

## Omissions that skew the picture

- pfile in [3] (post #4) says the flat/light mismatch "could be due to a difference in illumination between flats and lights, but in my experience it's some kind of motion". This is the only source that names an illumination difference as a candidate, and it ranks motion first. It would be an honest cite for mechanism 1/2, with the caveat.
- sharkmelley (#37) explicitly says exposure has nothing to do with the embossed look. The doc's Summary 2 depth-mismatch claim sits against this without mention.
- WillB in [3] also lists mirror flop (SCT collimation shift with OTA angle changing the beam angle between flats and lights) as a cause of misaligned donuts. It is relevant to an SCT and to flats taken at a different OTA angle, and not mentioned.

## Suggested fixes

1. Item 2b: cite only "position mismatch gives embossed" to [1]. Mark the depth-mismatch ring as the note's inference, supported only by the exposure-halving result, and note sharkmelley's dissent.
2. Item 3b: drop "or spectral" from the Summary, or mark it uncited.
3. Item 7: "one other user" (pyrasanth).
4. Item 12: "diffuse light may not reveal smaller particles on a bare sensor (no lens)".
5. Item 21: "reported that unidirectional mode looked to fix it in a one-day test", and note that Linwood's wheel was already unidirectional.
6. T row: say the 20 mm placement is by analogy to WillB's 15.5 mm = filters and hxnduke's 7.5-8 mm = sensor glass in [3].
