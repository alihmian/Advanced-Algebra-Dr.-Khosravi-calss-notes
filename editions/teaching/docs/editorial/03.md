# Lecture 03: Local rings (Introduction, continued)

- Status: `reviewed`.
- Author: `/root/author04`.
- Date: 2026-10-26.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section3.tex`.
- Original source ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/03.md`.
- Independent final reviewer: `/root/reviewer`; report `docs/reviews/03.md`.
- Preview: `build/lecture-03.pdf` (18 PDF pages: cover, section divider, 16 content frames).
- Final reviewed export: `output/pdf/lecture-03-teaching.pdf` (only after independent approval).

## Sources and teaching scope

All three pages of `sources/lectures/03  Introduction.pdf` (`primary`) were
read as actual 150-dpi handwritten page images, including marginal red
annotations. Source SHA-256:
`3e741e727bf4e039f5decead66b8e7ef5a1e6757bfabd25d38f3d093c28c2070`.
The frozen baseline ledger had no numbered question or verified source
coverage. Its complete eight-frame draft was independently audited, replaced
with the edited course material, and preserved as comments at the file's end.
No original root source, draft, ledger or output was edited.

All source subjects are retained: opening `Z/4Z` coset carry-over (omitted
from the baseline slides), the unique-prime/nilpotent/reduced-field exercise,
local-ring definition, fields and all prime powers, formal power series,
odd-denominator rationals, the `r`/`1-r` unit criterion, `R[x]` nonexample,
both ideal criteria, union of maximal ideals, failure of ideal-union closure,
and the union/Jacobson/local equivalence. The opening coset line intentionally
overlaps the preceding lecture's quotient discussion. The unique-prime
exercise remains an exercise; no unrelated solution or new topic was added.
Extra proof detail supplies the essential mechanisms for examples and taught
criteria rather than leaving their correctness as an assertion.

## Dependencies and conventions

- This lecture is explicitly about **commutative unital nonzero rings**.
  This is a local hypothesis. It does not change the general course's later
  noncommutative module convention. The manuscript explicitly gives the
  commutative/unital setting for its opening exercise; extending it to the
  ring criteria is essential for the usual maximal-ideal formulation.
- Lecture 01 supplies proper ideals, units, quotient rings, ring isomorphism
  theorem, maximal ideals, and `lec01:maximal-over-ideal` /
  `lec01:nonzero-spectrum` (existence via Zorn). Those existence statements
  are recalled in prose so isolated previews have no missing cross-reference.
- Lecture 02 supplies `lec02:radical-definitions` and
  `lec02:nilradical-theorem`: nilradical intersection and nilpotent-element
  description. Lecture 03 uses those statements only in its opening exercise.
  `mathcal N(R)` is defined here as a union of maximal ideals and is expressly
  distinguished from `nil(R)`.
- Added definitions: formal power-series multiplication, the explicit residue
  maps in the examples, and notation `R^×` for the units (also explained by
  the opening word "unit = invertible"). No localization theory is assumed.
- Dependency order: local definition -> nonunits in a local ring -> directly
  verified examples -> `r`/`1-r` criterion -> proper-ideal criterion ->
  `1+m` criterion -> general nonunit/union lemma -> final equivalence.
  Example proofs use direct proper-ideal containment, not the later theorem.
- Boundary checks: zero ring excluded from the two equivalent-conditions
  statements; prime-power example includes `n=1`; formal series use no
  convergence; rational representations use only odd denominators, including
  negative denominators; maximal ideals are proper; nonunits may not form
  an ideal; an arbitrary proper ideal does not suffice in the `1+m` criterion.

## Baseline question dispositions and newly found problems

There was no numbered baseline ambiguity. This does not mean its mathematics
was correct. New problems were resolved editorially as follows; these are
independently justified formulations, not claims about the lecturer's intent.

| Issue | Resolution | Mathematical justification | Frames |
| --- | --- | --- | --- |
| Opening exercise lacks `R≠0` (p. 1). | Add nonzero hypothesis, keep exercise unsolved. | Zero ring satisfies unit-or-nilpotent but has no prime ideal and is not a field. | `unique-prime-exercise` |
| Local proof says "only one prime" (p. 2 and baseline). | Replace by "only one maximal" and use the existence theorem to put nonunits into that ideal. | A local ring can have other prime ideals; a nonunit generates a proper ideal. | `local-definition`, `unit-criterion` |
| Ring criteria have no repeated commutativity/nonzero hypotheses. | Announce local session setting explicitly. | Zero-ring counterexample; if "maximal" means two-sided without commutativity, `M_2(F)` has a unique maximal two-sided ideal but `diag(1,0)` and its complement are both nonunits. | `setting` and theorem statements |
| Formal-series locality only asserted; marginal geometric inverse present. | Define formal multiplication; construct inverse by coefficient recursion and retain the geometric identity. | Each coefficient is a finite sum; constant term detects units. | `formal-series-units`, `formal-series-local` |
| Odd/even rational description could depend on representatives. | Prove parity independent for odd denominators; construct residue map. | `ad=bc` with `b,d` odd forces equal numerator parity. | `odd-denominator-ring`, `rational-residue-map` |
| Union-of-three-ideals example has no actual sets. | Give `0`, the two axes in `F2×F2`, their union and explicit failed sum. | `(1,0)+(0,1)=(1,1)` is omitted by the union. | `union-counterexample` |
| Final source/baseline proof has mislabeled implication arrows and invalid compressed claims. | Give clear cycle `(1)⇒(2)⇒(3)⇒(1)`; union is proper because it excludes 1, maximality then forces equality with every maximal ideal. | Direct proper-containment argument plus nonzero maximal-ideal existence. | `radical-characterization`, `union-ideal-implies-local` |

## Mathematical and pedagogical decisions

Frame names below have the prefix `lec03:`. Active frames all carry exact
source comments and matching stable editorial IDs.

| Decision ID | Source location / problem | Edited content and essential proof | Verification / reference | Frames |
| --- | --- | --- | --- | --- |
| L03-E01 | p. 1 opening quotient line; implicit ring setting | Retain all four cosets, announce commutative unital nonzero setting. | Direct quotient arithmetic; `2²=0 mod 4`. | `setting` |
| L03-E02 | p. 1 exercise | Recall nilradical result from lecture 02, add `R≠0`; retain three equivalent conditions as exercise. | Author independently checked equivalences using the prime intersection and nilpotent-unit lifting; no solution inserted. | `unique-prime-exercise` |
| L03-E03 | pp. 1-2 local definition and nonunit assertion | Define unique maximal ideal and prove units are exactly its complement, correcting "prime" to "maximal". | Earlier maximal-over-proper-ideal theorem; R1 Definition 10.18.1 / Lemma 10.18.3. | `local-definition` |
| L03-E04 | p. 1 field and prime-power examples | Identify unique maximal ideal for all `n≥1`; prove unit criterion with Bézout and reduction modulo p. | Each proper ideal contains only nonunits, hence is inside the exhibited ideal. | `finite-examples` |
| L03-E05 | p. 1 formal series and red geometric annotation | Give multiplication/recursion, prove inverse iff nonzero constant, exhibit quotient map/ideal and retain `(1-x)Σx^i=1`. | Formal coefficient calculation; no analytic limit. | `formal-series-units`, `formal-series-local` |
| L03-E06 | p. 1 rational example | Check representative parity, subring closure, reciprocal unit criterion, residue map and unique maximal ideal. | Cross multiplication with odd denominators; `A/m≅F2`. | `odd-denominator-ring`, `rational-residue-map` |
| L03-E07 | pp. 1-2 unit criterion proof | Correct hypotheses; forward direction uses maximal complement; converse supplies existence and contradictory two-maximal elements. | R1 Lemma 10.18.3; direct source-style proof avoids requiring CRT. | `unit-criterion`, `unit-criterion-converse` |
| L03-E08 | p. 2 polynomial nonexample and first corollary | Justify polynomial nonunits by degree; prove all proper ideals lie in the given ideal. | Unit cannot lie in a proper ideal. | `proper-ideal-criterion` |
| L03-E09 | p. 2 second corollary | Retain crucial maximality of m; justify product-unit inference using commutativity and explicit inverse. | `sa=1-t`, then `a(s(sa)^{-1})=1`; R2 supports `1+I` unit criterion. | `one-plus-maximal-criterion` |
| L03-E10 | pp. 2-3 union definition | Define union and Jacobson intersection separately; prove union is nonunits. | Maximal-over-proper-ideal theorem. | `union-maximals` |
| L03-E11 | p. 2 bottom three-ideal example | Give all three ideals and failed additive closure; editable four-point diagram. | Direct coordinate addition; two axes are maximal via projections onto F2. | `union-counterexample` |
| L03-E12 | p. 3 final theorem | Replace broken implication labels/proof with full three-way equivalence and explain properness/existence. | If union is proper ideal, every maximal ideal equals it. | `radical-characterization`, `union-ideal-implies-local` |

## Inspected verification references

- **R1:** The Stacks Project, [Section 10.18, tag 07BH](https://stacks.math.columbia.edu/tag/07BH), Definition 10.18.1 and Lemma 10.18.3 (tag 00E9), inspected 2026-10-26. The lemma explicitly includes the nonzero condition in the unit/complement criterion. Its spectrum/localization material is not added to the lecture.
- **R2:** The Stacks Project, [Section 10.19, tag 0AMD](https://stacks.math.columbia.edu/tag/0AMD), Lemma 10.19.1, inspected 2026-10-26. Used to verify the `1+I` unit mechanism and the commutative product-unit inference. No new Jacobson theorem from that reference is inserted into the slides.

No other outside citation is claimed. Formal-series and rational examples
are independently established by the displayed elementary constructions.

## Proof diagrams and visual decisions

1. `formal-series-local`: quotient-factorization triangle for the constant-term
   map `epsilon:C[[x]]→C`; paths send a series to its constant coefficient,
   kernel `(x)`. Induced quotient map is an isomorphism by the ring theorem.
2. `rational-residue-map`: triangle `A→F2`, `A→A/m`, `A/m→F2`. Odd denominator
   condition makes the residue independent of representatives.
3. `union-counterexample`: editable four-point square for `F2×F2`; blue points
   are exactly the ideal union, red omitted point is `(1,1)`. A labeled
   translation arrow sends `(1,0)` to `(1,1)` by adding `(0,1)`, directly
   explaining the failed closure. The square's gray edges are a coordinate
   guide, not ring homomorphism arrows.

All diagrams use LTR contexts and normal readable math. Long proof content
is split at mathematical construction boundaries; no shrink/tiny text used.
Wildcat type, colors, Persian direction and the proof alignment are retained.

### Source coverage: primary

| PDF page | Teaching frames | Mathematical audit | Decisions |
| --- | --- | --- | --- |
| 1 | `setting`, `unique-prime-exercise`, `local-definition`, `finite-examples`, `formal-series-units`, `formal-series-local`, `odd-denominator-ring`, `rational-residue-map`, `unit-criterion` | Entire page, including opening cosets and marginal geometric-series annotation, retained; necessary example proofs completed. | E01-E07 |
| 2 | `local-definition`, `unit-criterion`, `unit-criterion-converse`, `proper-ideal-criterion`, `one-plus-maximal-criterion`, `union-maximals`, `union-counterexample` | Forward/converse criteria, two corollaries, union definition and three-ideal example retained and corrected. | E03, E07-E11 |
| 3 | `radical-characterization`, `union-ideal-implies-local` | Full three-way equivalence supplied with valid implication directions and proof. | E12 |

## Author self-check and handoff

- [x] All three source page images read; all definitions/results/examples/exercises and marginal content accounted for.
- [x] Hypotheses and necessary definitions supplied; unique-prime and unique-maximal assertions distinguished.
- [x] Every new source issue resolved mathematically/editorially; no unsupported claim deferred.
- [x] Essential proofs reconstructed; no circular use of later theorem.
- [x] Three editable diagrams checked for domains, codomains and depicted operations.
- [x] Isolated build and all rendered pages visually inspected.
- [x] Stable draft/fingerprints handed to independent final reviewer; author edits paused.
- [x] Independent review approved after L03-R01 correction and affected-frame recheck.

Remaining mathematical limitations identified by the author: none. Review
approval remains pending. The stable draft has been handed to `/root/reviewer`
and author slide edits are paused until the independent report is returned.

### Build, visual self-check and stable fingerprint

- `make lecture LECTURE=03` passes, producing 18 PDF pages. Log `build/lecture-03.log`; full command output `build/author03-build.txt`.
- No overfull, missing-character or undefined-control warning appears. Shared theme bidi/font warnings were checked against the actual rendering.
- All 18 pages inspected in three numbered sheets at 110 dpi; individual full-size views checked pages 3, 7, 8, 9, 10, 14, 16 and 18 (all diagrams and dense/boundary frames). Final page 3 rechecked after the explicit `R^×` notation definition. No clipping, overlap, wrong math direction, unreadable diagram or missing glyph found.
- Render evidence: `build/visual/lecture03/manifest.json`, `page-01.png` through `page-18.png`, `sheet-01.png` through `sheet-03.png`.
- All 16 active content frames have unique `lec03:` labels, exact source comments and matching editorial IDs.
- Section SHA-256: `877f08d06f0e610712d2168535eb650cba5c765e09322f04204fc25903ac91af`.
- PDF SHA-256: `b1fb7b8dd233e761fdf212447144b7ff785a58222e7ca3f563225d8bf9dc0c15`.
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`.

This self-check is not independent approval. No reviewed export is authorized
by the author status alone. Next step: independent mathematical/visual review
of these exact source and rendered fingerprints.

### Review correction L03-R01 (2026-10-26)

Reviewer `/root/reviewer` correctly noted that saying the union of maximal
ideals "differs from" the nilradical can assert inequality for every ring,
which fails for fields (both are zero). In `lec03:union-maximals`, the text now
distinguishes the notation/construction explicitly while allowing equality
in some rings. This changes no theorem or proof. `make lecture LECTURE=03` passes. The full deck was rerendered, and affected
PDF page 15 was inspected individually: the new wording is legible with no
clipping, overlap or direction issue. The current stable fingerprint above
reflects this correction; author edits are paused for affected recheck.

### Final independent approval

On 2026-10-26 `/root/reviewer` approved the corrected stable draft, rechecked
PDF page 15 and neighbors 14/16, and confirmed no unrelated source change.
The three current fingerprints above match `docs/reviews/03.md`. No substantive
finding remains. The next step is coordinator export and milestone commit;
any later substantive edit reopens review.


### Coordinator-authorized inactive archive preservation (2026-10-28)

The complete frozen baseline is now encoded directly as percent-space comments
from `git show` bytes, preserving original trailing spaces and EOF exactly.
This restores four spaces on frozen line 211 and the original lack of final LF.
The prefix before the archive remains byte-identical, with 16 active frames
and 16 labels unchanged. Build and exported PDF bytes are unchanged;
no rebuild or mathematical edit was made. See `docs/preservation-audit.md` for
the before/after source hashes and unchanged prefix/PDF hashes. The separate
reviewer/coordinator must rebind the existing approval to the new section hash;
this preservation operation is not a new final review.
