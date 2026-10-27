# Lecture 05: Maximal Submodules

- Status: `reviewed`.
- Author: `/root/course_audit`.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section5.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/05.md`.
- Final reviewed PDF: `output/pdf/lecture-05-teaching.pdf` (coordinator exports after approval).

## Sources and scope

All eight actual handwritten images were read at 150 dpi, under
`build/source-pages/lecture-05/primary/`. The source is
`sources/lectures/05 Maximal submodule.pdf`, variant `primary`, SHA-256
`875f0c7749bfdc8fd1a5b71ea71869e75855e262192d5bc017faa043e2cc601d`.
The author read the complete frozen ledger and its six question entries, plus
`git show BASE:docs/ambiguities/lecture05/main.tex`, including literal fragments
and consequences. The whole copied active draft was inspected and retained
verbatim as comments after the edited frames.

The teaching draft has 21 content frames (23 PDF pages with cover/divider).
Every source theorem, proof, definition and example remains accounted for.
Complement terminology from source p. 8 is moved before its first substantial
use in the p. 4 theorem. The p. 2 “building blocks” note becomes a precisely
limited finite-simple-factor preview; it does not assert that every module is
semisimple or has a composition series. The incomplete rational decomposition
on p. 8 receives its essential short proof. No unrelated result was added.

## Dependencies and conventions

- Ring associative and unital; modules are unital **left** modules, recalling
  lecture 04's transition. Commutativity is only a local special case.
- Lecture 01 Zorn and ordered-chain facts; lecture 04 generated submodules,
  cyclic modules, first isomorphism, internal sums/directness and finite
  supports. The required submodule correspondence is proved here in
  `lec05:submodule-correspondence`, before the maximal/simple equivalence.
- Maximal submodule is explicitly defined before its first theorem, including
  properness. “Minimal left ideal” is always minimal **nonzero**.
- The cyclic quotient uses the left ideal `Ann_R(a)`, not an unsupported
  two-sided annihilator. `R/I` in this passage is a left module, possibly not
  a ring. The commutative maximal-ideal example remains as a special case of
  the stated maximal-left-ideal result.
- The strong complement theorem retains the exact input family: for any
  `K≤M=sum_i M_i` with simple `M_i`, there is `J⊆I` such that
  `M=K⊕(⊕_(j∈J) M_j)`. Its complete finite-support/Zorn proof is provided
  here, so lecture 06 may use this theorem without circularity.
- The “building blocks” remark introduces a finite chain with simple factors
  as a preview only; the systematic length discussion remains in lecture 13.
- The vector-space complement example uses the familiar undergraduate basis
  extension argument. The later module-basis development is not presumed for
  arbitrary rings. `K_4=Z_2⊕Z_2` is identified with `F_2^2`; its subgroups
  are exactly its vector subspaces.
- Zero/empty cases checked: maximal existence assumes `M≠0`; proper ideals
  exclude the zero ring automatically; a simple module is nonzero. The
  complement theorem permits `M=0`, an empty family and `K=0`, with `J=∅`.
  The chain posets have explicit bounds for empty chains. Rational claims
  distinguish `0` and all of `Q` from proper nonzero submodules.

Stable labels coordinated with lecture 06's author:
`lec05:maximal-existence`, `lec05:simple-definition`,
`lec05:simple-classification`, `lec05:maximal-quotient-simple`,
`lec05:simple-sum-complement`, `lec05:direct-sum-corollary`,
`lec05:direct-summand-definition`, `lec05:complemented-definition-examples`.
The full simple-sum complement result and finite-support details were confirmed
in a direct author-to-author message before lecture 06 used them.

## Baseline question dispositions

All six are **resolved editorially for this edition**, not represented as
answers about the handwriting and not changes to the frozen reference edition.
Historical IDs survive in source comments and archived draft evidence.

| Issue | Source location | Teaching decision and reason | Frames (`lec05:` prefix) |
| --- | --- | --- | --- |
| L05-Q01 | p. 2 top, “every ideal” | Add properness, since `R` is not contained in any proper maximal ideal. Apply maximal-submodule theorem to cyclic regular module. | `ideal-corollary` |
| L05-Q02 | p. 2 finite-length question mark | Use the analogy only for a displayed finite chain with simple factors; explicitly distinguish factors from direct summands. Formal length remains a later topic. | `building-blocks` |
| L05-Q03 | p. 2 modular examples | State `p` prime. Field simplicity and cyclic prime-order group justify both scalar-ring versions. | `ideal-examples` |
| L05-Q04 | p. 8 corollary uses I after choosing J | Use `M=⊕_(j∈J)M_j`; this follows with `K=0`. Entire initial family may be dependent (even repeated simple summands). | `direct-sum-corollary` |
| L05-Q05 | p. 8 “no nonzero submodule of Q has a complement”, unfinished proof | Restrict to proper nonzero submodules; prove two nonzero rational subgroups meet, using a common nonzero integer multiple. The trivial complements of `0` and `Q` are displayed separately. | `rational-intersection`, `rationals-no-complement` |
| L05-Q06 | pp. 2-3 quotient by maximal ideal | State general maximal **left** ideal `I` and `R/I` as a left module; the commutative case is included. Maximal two-sided alone would not suffice. | `maximal-quotient-simple`, `simple-classification` |

No mathematical limitation remains open. No live clarification or pending-user
approval wording occurs in active teaching slides.

## Mathematical and pedagogical changes

| ID | Problem/source | Completed or corrected teaching argument | Frames (`lec05:` prefix) |
| --- | --- | --- | --- |
| L05-E01 | The first theorem uses maximality before a definition; p. 1 and convention p. 2 | Define proper maximal submodule and distinguish maximal from greatest. Recall unital left convention first. | `maximal-definition` |
| L05-E02 | Chain union and finite-family “why?” steps, pp. 1-2 | Check closure; finite generators lie in finitely many chain members, one contains all. Their generation contradicts properness. Include empty chain and identify the Zorn element as globally maximal. | `maximal-existence`, `finite-generation-proof` |
| L05-E03 | Q01, p. 2 | Proper-left-ideal corollary via `R=<1>`, commutative case as specialization; zero-ring boundary explicit. | `ideal-corollary` |
| L05-E04 | Simple definition/cyclicity, p. 2 | Nonzero simple; field example justified; `a=1a` ensures `Ra≠0` and hence equality. | `simple-definition` |
| L05-E05 | Q03 and minimal ideals, pp. 2-3 | Prime modular examples and minimal nonzero left ideal. Show its submodules are left ideals below it. | `ideal-examples` |
| L05-E06 | Q06 and quotient simplicity, p. 3 | Prove the maximal-submodule/simple-quotient equivalence using the explicit correspondence proved under E17 and nonzero quotient. Keep left-ideal and ring-quotient distinction explicit. | `maximal-quotient-simple` |
| L05-E07 | Classification proof, p. 3 | Typed surjection `r↦ra`, kernel `Ann_R(a)`, first isomorphism and maximality of that left ideal. | `simple-classification` |
| L05-E08 | Q02 and Z counterexample, pp. 2-3 | Finite-simple-factor preview rather than an unrestricted claim; show `nZ` contains `2nZ` for nonzero n. | `building-blocks` |
| L05-E09 | Complement definitions appear after their use, p. 8 | Move them before theorem. Internal complement must be inside the specified ambient module; note nonuniqueness. | `direct-summand-definition` |
| L05-E10 | Strong complement theorem and admissible families, p. 4 | Separate initial possibly dependent family, selected independent subfamily, and complement to fixed K. Define `D_H`, poset and empty sum. | `simple-sum-complement`, `complement-poset` |
| L05-E11 | Chain-directness proof, pp. 4-5 | Use distinct finite indices and finite chain domination; arbitrary zero relation forces each component zero. | `chain-sum-direct` |
| L05-E12 | Source says intersection proof “as above”, p. 5 | For each x choose finite support inside one admissible chain member and use its zero intersection with K. Apply Zorn only after both conditions. | `chain-disjoint-zorn` |
| L05-E13 | Maximal family extension, pp. 6-7 | If `N≠M`, choose simple `M_beta` not in N. Intersection is zero, beta lies outside J, the enlarged family is direct; calculate `m_beta=x-d∈N∩M_beta=0` to prove disjointness. Contradict **strict** enlargement. | `adjoin-component`, `complement-proof-end` |
| L05-E14 | Q04, p. 8 | Selected-subfamily direct-sum corollary with correct J; every such sum is complemented. Include empty case. | `direct-sum-corollary` |
| L05-E15 | Two examples, p. 8 | Basis extension for vector spaces; identify Klein group and why F2-complements are also Z-module complements. | `complemented-definition-examples` |
| L05-E17 | Review L05-R01; correspondence used on p. 3 | Supply the preimage submodule, surjective-image identity, inverse identity via equal cosets modulo N, order preservation and endpoints before the maximal/simple equivalence. Lecture 04 is not credited with this missing result. | `submodule-correspondence`, `maximal-quotient-simple` |
| L05-E16 | Q05 and unfinished proof, p. 8 | For nonzero a/b∈A and c/d∈B, `(bc)(a/b)=ac=(ad)(c/d)≠0`. Thus no proper nonzero subgroup of Q can have a nonzero complement; conclude Z has none and Q is not complemented. | `rational-intersection`, `rationals-no-complement` |

## Verification references actually inspected

- [Noam Elkies, Characterizations of semisimple modules](https://people.math.harvard.edu/~elkies/M250.04/semisimple.html),
  equivalence of conditions (1)-(3), specifically the proof paragraphs for
  `(1)⇒(2)` and `(2)⇒(3)`: maximal independent subfamily and a complement
  disjoint from a prescribed submodule. Inspected 2026-10-26. The essential
  finite-support chain and enlarged-family calculations are reconstructed in
  full from the handwritten proof; they are not replaced by the reference's
  abbreviation. Its later cyclic argument's phrase “ring R/I” is not used.
- [John Beachy, Abstract Algebra II excerpt](https://faculty.niu.edu/math_beachy/aaol/modules2.shtml),
  §10.5, Theorem 10.5.2: a submodule of a sum of simple modules has a
  complement that is itself a direct sum of minimal submodules. Inspected
  2026-10-26, as an independent statement check. No later semisimple-ring,
  injectivity or decomposition results from this page are imported here.

No reference was cited without inspection; no quotation is inserted in slides.
The elementary rational intersection calculation is proved directly.

## Diagrams and visual decisions

Four editable diagrams follow the approved pilot: explicit `LTR`, `>=Stealth`,
readable math fonts, no raster proof graphics.

1. `finite-generation-proof`: a proof-dependency chain from the finitely many
   generators inside one `N_*`, through `M⊆N_*`, to the contradiction with
   properness. These are inference arrows, not additional module maps.
2. `maximal-quotient-simple`: inclusion chains `N≤K≤M` and `0≤K/N≤M/N`, with
   the canonical quotient `q:K→K/N`, explaining the correspondence used in
   maximality. No unsupported ring structure on the quotient is shown.
3. `simple-classification`: `R→M`, `R→R/I`, and induced `R/I→M`; the triangle
   commutes because `r` evaluates to `ra` by either path. Domains and left
   actions checked; the induced arrow is the earlier first-isomorphism map.
4. `chain-sum-direct`: inclusion of a finite index support in one chain member
   `H_*`, then in the union `S`, locating the essential finite-support step.

A first rendered self-check detected hard-to-read Persian text inside a
mathematical set-builder and mixed-direction theorem/equivalence displays.
The author replaced them with Persian prose/list conditions and ordinary
centered mathematical formulas. The rational proof's editorial-process remark
was moved out of teaching prose; provenance remains in comments and this ledger.

### Source coverage: primary

| PDF page | Teaching frames (`lec05:` prefix) | Mathematical audit | Decisions |
| --- | --- | --- | --- |
| 1 | `maximal-definition`, `maximal-existence`, `finite-generation-proof` | All theorem, poset, union and finite-generation steps accounted for | E01-E02 |
| 2 | end of `finite-generation-proof`, `ideal-corollary`, `simple-definition`, start of `ideal-examples`, finite-factor preview in `building-blocks` | Convention, corollary, definitions, field/modular/minimal examples, analogy all retained | E01-E05, E08; Q01-Q03 |
| 3 | `ideal-examples`, `submodule-correspondence`, `maximal-quotient-simple`, `simple-classification`, Z example in `building-blocks` | Quotient example and classification, source proof, no-simple-submodule remark and maximal quotient checked | E05-E08, E17; Q06 |
| 4 | `simple-sum-complement`, `complement-poset`, beginning of `chain-sum-direct` | Statement and both admissibility conditions retained; nonempty poset/chain bound setup checked | E10-E11 |
| 5 | `chain-sum-direct`, `chain-disjoint-zorn` | Both finite-support checks complete before Zorn | E11-E12 |
| 6 | `adjoin-component`, start of `complement-proof-end` | Simplicity dichotomy, new index, directness and disjointness setup checked | E13 |
| 7 | `complement-proof-end` | Every element calculation and strict maximality contradiction complete | E13 |
| 8 | moved definitions in `direct-summand-definition`, `direct-sum-corollary`, `complemented-definition-examples`, `rational-intersection`, `rationals-no-complement` | Index repair, complements, examples and essential rational proof complete | E09, E14-E16; Q04-Q05 |

## Author self-check and handoff

- [x] All eight actual source pages and all source items accounted for.
- [x] Definitions before use, local hypotheses and essential proof steps checked.
- [x] All six baseline issues resolved editorially with reasons.
- [x] Diagrams checked for maps/inclusions or clearly identified proof implications.
- [x] Final build and final all-page rendered self-check recorded.
- [x] Stable draft handed to independent final reviewer with three fingerprints.
- [x] L05-R01 correction incorporated and independently rechecked; review approved 2026-10-27.

### Initial author verification (2026-10-26)

`make lecture LECTURE=05` succeeds. The preview is `build/lecture-05.pdf`,
22 pages. Command output is `build/author05-build.log`; diagnostics are
`build/lecture-05.log`. There are no overfull boxes, missing-glyph reports,
undefined controls or unresolved mathematical limitations. Shared unicode-math
compatibility notices and underfull cover boxes remain; the familiar endL/endR
diagnostic pattern was checked against the rendered Persian and revealed no
visible direction defect. Shared configuration was not changed.

Rendered with the bundled Python and
`scripts/review_pdf.py build/lecture-05.pdf --name author05 --dpi 125 --columns
2 --rows 2`. All 22 pages were read on the six contact sheets, and all four
diagram frames were additionally inspected individually (PDF pages 5, 9, 10,
15). Revised pages 9, 11, 14, 19 and 21 were rechecked individually after the
RTL/prose adjustments. No clipping, overlap or illegible mathematical labels
remains. Evidence is `build/visual/author05/manifest.json` and its page images.

Fingerprints for the corrected stable version are recorded below.

Review L05-R01 requested the essential correspondence construction. The
author added it on 2026-10-27; affected-frame rendering and the updated stable
fingerprints are recorded below. This is an author correction, not approval.


### L05-R01 author correction and stable recheck handoff (2026-10-27)

Added the preceding `lec05:submodule-correspondence` frame with both inverse
identities, preimage closure, containment of N, order preservation and endpoints.
The next frame explicitly invokes this proved correspondence. The dependency
list no longer attributes correspondence to lecture 04. This adds one source-
linked essential lemma frame; the archived baseline draft is untouched.

`make lecture LECTURE=05` succeeds with 23 PDF pages (21 content frames).
The log has no overfull box, missing character or undefined control sequence.
Rendered the corrected full PDF with the bundled Python and
`scripts/review_pdf.py build/lecture-05.pdf --name author05-r01 --dpi 125
--columns 2 --rows 2`. Individually inspected PDF pages 8-11: preceding examples,
the new proof, maximal/simple equivalence and the adjacent classification.
All formulas and Persian prose are legible, with no clipping or overlap. The
remaining content is unchanged apart from shifted pagination. Render evidence:
`build/visual/author05-r01/manifest.json`.

- Section SHA-256: `e524d4f53326f09530820df4cc62b598cafd91b4fecb192900e8b20c6482047d`
- PDF SHA-256: `2c64c06ddf4dca1f9455dc7148f844c71cfbd25ca3488b8bcc9f4b6013d501f6`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Independent reviewer `/root/reviewer` approved this exact corrected draft on
2026-10-27, closing L05-R01 after reconstructing the correspondence and
individually reinspecting all 23 pages. See `docs/reviews/05.md`. Slides remain
frozen; coordinator export remains pending. The author does not self-approve.
