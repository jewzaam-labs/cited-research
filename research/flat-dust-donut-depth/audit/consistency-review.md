# Consistency Review — Dust-Donut Depth: Sky Flats vs Panel Flats vs Lights

Reviewer: Claude Code (claude-sonnet-5-5)
Date: 2026-12-22
Scope: All markdown files in `research/flat-dust-donut-depth/` — README.md, analysis.md, citations.md, references/*.md (3 files). No web access; all findings derived from the deliverable files themselves. `audit/citation-audit.md` was not read.

This review is independent of the research conversation that produced the files. It checks *cross-file internal consistency* only (numbers, claims, source numbering [1]-[5], relative links, hedging). It cannot re-verify primary-source claims; see `audit/citation-audit.md` for that.

---

## Summary Table

| ID | Severity | File(s) | Category | Status |
|----|----------|---------|----------|--------|
| CR-01 | MINOR | README.md Limitations vs citations.md | Count/tier mismatch: "one a vendor article, four forum threads or vendor pages" | OPEN |
| CR-02 | MINOR | analysis.md Observation (last line) vs observation table | Conclusion not supported by the table's variables | OPEN |
| CR-03 | MINOR | README.md vs analysis.md | Observation data and its "unpublished" caveat absent from README | OPEN |
| CR-04 | MINOR | README.md Decision framework step 1 vs analysis.md | Hedging mismatch: "no shift points to depth" | OPEN |
| CR-05 | MINOR | analysis.md Summary bullet 3 vs mechanism 2 / README | Hedging mismatch: penumbra claim stated flatly | OPEN |
| CR-06 | MINOR | README.md vs citations.md [1] / references | "Single forum case" vs two users reporting a cure | OPEN |
| CR-07 | MINOR | analysis.md vs references/citations.md | Details present only in analysis (traceability) | OPEN |
| CR-08 | MINOR | analysis.md Observation table | Undefined baselines ("reference morning flat", "four of five nights") | OPEN |

No MODERATE or CRITICAL findings. No numerical disagreement between files was found.

---

## Issue Detail

### CR-01 — MINOR: Source-type count in README Limitations

**Files:** README.md line 32; citations.md
README: "Five sources total, one a vendor article, four forum threads or vendor pages."
citations.md: [1], [3], [4] are Tier 4 forums (three). [2] Diffraction Limited is a manufacturer article and [5] Imatest a vendor page (two Tier 2).
The sentence reads as 1 article + 4 forum/vendor, which is 3 forums + 2 vendor items in fact. The total of five is correct; the split is muddled.
**Expected:** "three forum threads, two vendor pages (one an article)".

### CR-02 — MINOR: "Only variable" conclusion not shown by the table

**File:** analysis.md line 30 vs table lines 19-26
"The only variable that separated good flats from bad ones was when and how the flat was taken, not sky versus panel as such."
The table records no variable for flat level/ADU, exposure or time of day for most rows, and it shows morning sky flats at depth 0.92-1.00 (and over-correcting at about -0.3) while panel flats leave ±0.02. That is a correlation with sky vs panel (morning vs evening and source type are confounded), not a demonstrated isolation of "when and how". The statement is also not hedged as owner inference, unlike the distance estimate right above it ("That placement is inference").
**Expected:** mark as the owner's interpretation, or cite which rows isolate time/method.

### CR-03 — MINOR: README omits the observation and its caveat

**Files:** README.md vs analysis.md lines 15-30, 57
README row 4 says "measured data on one rig argues against it", and analysis Limitations say the observation figures are unpublished owner measurements. README's own Limitations section does not mention that this rig data is unpublished and unsourced, and the table has no pointer to it. A reader of README only cannot tell the "measured data" is not one of the five sources.
**Expected:** one line in README Limitations (or row 4) saying the rig data is unpublished owner measurements, see analysis.md.

### CR-04 — MINOR: Decision step 1 hedging

**Files:** README.md line 24 vs analysis.md line 10, 39
README: "A shift points to filter or dust movement; no shift points to depth."
analysis.md states a depth mismatch without movement is "inference, not stated in a source", and mechanisms 2 and 3 (geometry, spectrum) are unquantified. "Points to depth" is stronger than the analysis supports.
**Expected:** "no shift leaves depth/illumination mechanisms (1-3) open".

### CR-05 — MINOR: Penumbra claim hedged inconsistently

**Files:** analysis.md line 11 vs line 37; README.md key table row 2
Summary bullet 3 states "A shadow is a penumbra whose contrast is diluted by oblique light [4]" without qualification. Mechanism 2 and README ("plausible, unquantified", "photographic not telescopic") correctly qualify it as qualitative, forum-level, camera-lens context. Citations [4] also carries the "camera-lens context, not telescope" caveat. The summary line should carry the same qualifier.

### CR-06 — MINOR: "Single forum case" vs two users

**Files:** README.md line 9 and key table row 1; analysis.md line 36, 54; references/illumination-and-flat-level.md line 10
README calls the C11 thread "a single forum case" and row 1 "one forum case with a cure". The reference file and analysis report a second user (C14 Edge, different camera) cured by lowering ADU 32K to 20K, in the same thread. "Single thread" is accurate (analysis Limitations say this); "single case" is not. Also, citations.md [1] mentions the C14 user but not the cure or the 32K to 20K figure, so the figure appears only in the reference file. The C14 cure is not "halving" (20/32 = 0.625), which README step 2 ("about half the ADU") does not claim to match; consistent but worth noting.
**Expected:** "single thread" wording; add the 32K to 20K figure to citations [1].

### CR-07 — MINOR: Claims traceable to analysis.md only

**File:** analysis.md
- Line 12: poster "guessed a dim reflection or refraction pattern and called the result unexplained [1]" is in no reference file or citations entry (reference files carry only the "not consistent with how I understand the flat to operate" quote).
- Line 28: "a poster in [3] computed about 15.5 mm for dust on filters in a similar system". The reference file says only "15.5 mm example read as dust on the filters"; "similar system" is not stated there or in citations [3].
- Line 39: "uneven filter loading" is the analysis wording for the reference file's "partly-populated wheels".
These may be correct against the primary sources, but the reference layer does not back them.

### CR-08 — MINOR: Undefined baselines in the observation table

**File:** analysis.md lines 19-26
"a reference morning flat" is not identified (which date, which flat). "on four of five nights" does not say what happened on the fifth. Not an inconsistency, but the 0.92-1.00 and ±0.02 ranges cannot be checked or reproduced from the file.

---

## Items Verified Consistent

**Source numbering:** All five sources [1]-[5] exist in citations.md and every in-text number in README, analysis and the three reference files maps to the right source (spectrum file uses only [2]; dust file uses [1], [3]; illumination file uses [1], [4], [5]). No [6] or higher, no unused source.

**Numbers repeated across files:**
- Distance formula `D = P × d × f` in analysis, dust reference, citations [3] identical. Arithmetic check: 540 × 3.76 µm × 10 = 20,304 µm, about 20 mm. Matches "about 20 mm".
- 15.5 mm example: analysis, dust reference, citations [3] identical (citations also lists 7.5-8 mm, not repeated elsewhere).
- "about half its brightness above 700 nm", "deep blue weighted spectrum", "poor match to the night sky": analysis, spectrum reference, citations [2] identical.
- C11 + EFW, green only, stable over a month, March/2022: README, analysis, illumination reference, citations [1] identical. Observation window 2026-11-18 to 2026-12-21 (about 33 days) agrees with the "within about 0.4 px" and "well under one pixel" statements in mechanism 4.
- Halved green flat exposure, ring gone from stack, lower contrast in flat: README, analysis, illumination reference, citations [1] ("post #38") consistent.
- Observation table numbers (0.4 px, 0.92 to 1.00, 0.61 and 0.62, -0.3, -0.02 to +0.02, bias none, 540 px, 3.76 µm, f/10, 2350 mm) each appear once, in analysis.md only; none are repeated elsewhere, so there is no cross-file mismatch. The 540 px / 3.76 µm / f/10 inputs are the same in the table preamble and the distance sentence.

**"One other user":** analysis.md line 36 ("one other user ... C14 with a different camera and the same cure") matches illumination reference line 10 (C14 Edge, different camera, ADU 32K to 20K) and citations [1] ("a C14 user with the same issue").

**Hedging that matches:** "unexplained"/"not settled" in README and analysis; Tier 4 for [1] in README, analysis, citations; "no source ties spectrum to dust shadows" in README row 3, analysis summary, mechanism 3, spectrum reference; four candidate mechanisms in README and four numbered mechanisms in analysis; "inference" flags on the distance placement and depth-mismatch reasoning; the unidirectional-mode one-day test caveat in README row 4, analysis, dust reference and citations [3].

**Links:** All relative links resolve: README to analysis.md, citations.md, references/, audit/; analysis.md to citations.md, references/ and the three reference files by exact filename, audit/citation-audit.md, and audit/consistency-review.md (this file); all three reference files link `../citations.md`.

**Cloudy Nights access:** "blocks automated clients; read via headed browser" consistent between analysis Limitations and citations [1].

---

## Reconsideration Pass

CR-02 was weighed as possibly MODERATE because it is a conclusion drawn from unpublished data, but the file already labels the whole observation section as unpublished owner measurements, so it stays MINOR. CR-04 was weighed against the README being a decision aid; it stays MINOR because step 2 and 3 still test the depth mechanisms. No severity changes.
