# Lecture 06: Simple and semisimple modules

- Status: `reviewed`.
- Author: `/root/author04`.
- Date: 2026-10-26.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section6.tex`.
- Original source ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/06.md`.
- Independent final reviewer: `/root/reviewer`; report `docs/reviews/06.md`.
- Preview: `build/lecture-06.pdf` (21 PDF pages: cover, section divider, 19 content frames).
- Final reviewed export: `output/pdf/lecture-06-teaching.pdf` (pending independent approval).

## Sources and teaching scope

All eight manuscript pages of `sources/lectures/06 simple and semisimple
modules.pdf`, variant `primary`, were inspected as actual page images, including
the red dual-number counterexample and both sides of the equality/isomorphism
conflict. Immutable source SHA-256:
`de877be7da84c91bf8b35caa81c4d5a4a5f00a3a0e8a1cb475f3f5871046e91d`.
The frozen lecture ledger and both questions in its original question source
were read. The course reconnaissance report was also read. The 17-frame
baseline is retained as comments after the edited active frames; it is
historical evidence and carries no extra active claims. All edits and renders
are inside this edition; no original reference-edition file was modified.

All source subjects are retained: inheritance of complementability by
submodules/quotients, the converse question and counterexample, existence of a
simple submodule, the corrected subfamily theorem and its quotient proof,
three equivalent semisimple conditions, the sum of all simple submodules,
definition and synonym, passage from semisimple regular module to all modules,
and finite decomposition into minimal left ideals. The original “why?” prompts
needed for the essential proofs are answered by previously proved inheritance
and by restriction of an independent family. The converse question is answered
by the source's own counterexample, with the necessary coefficient hypothesis
and proof added. No unrelated exercise is solved or topic added.

## Dependencies and conventions

- Associative unital rings and unital **left** modules throughout. Ring
  commutativity is not assumed. The local example uses a field `F`, hence its
  dual-number ring is commutative. All isomorphisms there have their scalar
  action specified explicitly.
- Lecture 04 prerequisites: submodules, quotient maps, first isomorphism
  theorem, cyclic classification and finite-support direct sums:
  `lec04:first-isomorphism`, `lec04:cyclic-structure`,
  `lec04:external-direct-sum`, `lec04:direct-sum-criterion`.
- Lecture 05 prerequisites confirmed directly with its author:
  `lec05:simple-definition`, `lec05:maximal-existence`,
  `lec05:maximal-quotient-simple`, `lec05:simple-sum-complement`,
  `lec05:direct-sum-corollary`, `lec05:direct-summand-definition`,
  `lec05:complemented-definition-examples`.
- The strong simple-sum complement theorem supplies, for a given family of
  simple submodules summing to `M` and **any** `N≤M`, a subset `J` such that
  `M=N⊕(⊕_{j∈J}M_j)`. Its finite-support/Zorn proof belongs to lecture 05;
  lecture 06 uses this earlier theorem, not the semisimple equivalence being
  proved here. No circular dependency is introduced.
- Needed recall definitions are given before use: complemented, complement,
  simple (nonzero), and the unital left convention. Semisimple terminology
  is first defined after its equivalence proof. The dual-number example is
  initially called noncomplemented; its nonsemisimplicity is stated only after
  that definition.
- Complementability is transported through an isomorphism by images/inverse
  images of direct decompositions before that fact is used in the existence
  proof or regular-module argument.
- Annihilator of an element is only a **left ideal** in general. Quotients
  `R/I` and `R/J` in those arguments are left modules, not assumed quotient
  rings. Submodules of the regular left module are left ideals.
- Boundary checks: zero module is complemented and semisimple but not simple;
  empty simple families/sums/direct sums allowed; nonzero complemented modules
  have a nonzero cyclic submodule because `a=1a`; zero ring admits only the
  zero unital module; finite regular decomposition is empty for the zero ring.
  Every minimal left ideal in a nonempty decomposition is explicitly nonzero.

## Baseline question dispositions

These are editorial decisions with mathematical justification, not user
answers or claims to have identified the lecturer's precise intended symbol.
No pending-user-approval notice remains in active slide text. Historical label
aliases containing `pending` are retained solely for stable references; their
content is fully corrected. The frozen question PDF/source remain unchanged.

| Source issue | Editorial disposition | Justification / checked evidence | Affected frames |
| --- | --- | --- | --- |
| L06-Q01, p. 3 red example: coefficient `R` unspecified. | Resolved as L06-E04: choose an arbitrary field `F`; set `S=F[x]/(x²)` and `N=(ε)`. | The explicit actions show `N≅F≅S/N` as simple S-modules. If a complement L existed, `1=n+l` would give `0≠ε=εl∈N∩L=0`. The unit formula shows the unique maximal ideal is N. Choosing a field is a valid nearest source-scope counterexample; arbitrary coefficient rings would not justify the source's simplicity claims. | `extension-counterexample` (alias `extension-counterexample-pending`), `extension-does-not-split`, `semisimple-module-definition` |
| L06-Q02, pp. 4-5: statement equality, proof isomorphism. | Resolved as L06-E06/E07: assert `N≅⊕_{j∈J}M_j`, not equality with the given coordinate submodules. | The source proof compares two complements through `M/C`. The diagonal line in `F²` differs from every coordinate subfamily sum, while isomorphic to either axis. Both quotient restrictions are explicitly checked isomorphisms. | `submodule-decomposition` (alias `submodule-decomposition-pending`), `submodule-decomposition-proof`, `complement-comparison-map` |

## Mathematical and pedagogical decisions

Frame names inherit the prefix `lec06:`. Every coherent active frame group has
exact source-page comments and matching editorial IDs.

| Decision ID | Source location / issue | Edited formulation and essential proof | Verification | Frames |
| --- | --- | --- | --- | --- |
| L06-E01 | p. 1 begins with complemented modules; definitions from earlier lecture. | Recall unital left convention, complements and simple nonzero modules before substantive use; check zero/simple complemented cases. | Direct definition checks; lecture 05. | `prerequisites` |
| L06-E02 | pp. 1-2 intersection proof can be mistaken for unrestricted lattice distributivity. | Keep `K≤N`, derive `N=K⊕(N∩L)` from both inclusions and prove directness explicitly. Compress routine inclusion algebra without omitting its mechanism. | For `x=k+l∈N`, containment gives `k∈N`, hence `l=x-k∈N∩L`. | `complemented-submodule-quotient` (aliases `intersection-forward`, `intersection-reverse`) |
| L06-E03 | p. 2 projection proof has implicit well-definedness/linearity and isomorphism transport. | Define projection by unique decomposition, check kernel/image, factor through quotient; explain transport of complements. | First isomorphism theorem and coordinate operations. | `complemented-quotient` |
| L06-E04 | pp. 2-3 converse and unclear field hypothesis. | Use field F, make S-module action and two simple identifications explicit, prove no complement, and verify unique maximal ideal by the inverse formula. Do not write the F-vector-space decomposition as an S-module decomposition. | `ε²=0`, `a+bε` inverse when `a≠0`, and the contradiction `ε=εl∈N∩L`. | `extension-counterexample`, `extension-does-not-split` |
| L06-E05 | p. 4 nonzero complemented module contains simple. | Make cyclic reduction, proper left annihilator, containing maximal left ideal, transported maximal submodule and nonzero simple complement explicit. | Earlier maximal-existence/quotient-simplicity results; `C/K≅R/J`. | `simple-submodule-cyclic`, `simple-submodule-complement` |
| L06-E06 | p. 4 false equality formulation. | Replace equality by module isomorphism, and show why with an explicit diagonal example. | In F² the subfamily sums are 0, two axes, and F²; diagonal differs from all. | `submodule-decomposition` |
| L06-E07 | pp. 4-5 two-complement quotient proof implicit. | Select J0 then J1 using the prior strong theorem, split finite-support families into B and C, compare `N` and `B` through `M/C`; give explicit `theta`. | Each restricted quotient has zero kernel and full image; `theta=q_B^{-1}q_N`. | `submodule-decomposition-proof`, `complement-comparison-map` |
| L06-E08 | p. 5 three-way equivalence and earlier-proof references. | State empty-family case, identify exactly how the lecture 05 theorem proves the first two implications. | No circular use of semisimplicity; arbitrary families handled by the prior Zorn theorem. | `semisimple-equivalences`, `sum-direct-complemented` |
| L06-E09 | p. 6 “why is the complement complemented?” prompt is an essential dependency. | Use the opening inheritance theorem, then simple-existence theorem, to contradict disjointness from sum of all simples. | Any simple P′ in the nonzero complement is also a simple submodule of M, so belongs to both summands. | `sum-of-all-simple-submodules` |
| L06-E10 | p. 6 semisimple definition/synonym. | Retain both Persian names, derive submodule/quotient inheritance, and state the zero module and earlier dual-number conclusions after definition. | Equivalence with complementability plus opening theorem. | `semisimple-module-definition` |
| L06-E11 | pp. 6-7 regular ring implies all modules; side conventions implicit. | State `_R R`, retain left ideals in cyclic proof, explain `M=ΣRa` via unitality and flatten the finite sums of simple submodules. | All Ra inherit regular semisimplicity; the sum of their simple submodules equals M. Zero-ring case checked. | `modules-over-semisimple-ring-cyclic`, `modules-over-semisimple-ring-general` |
| L06-E12 | p. 7 ring definition/finite-decomposition statement. | Specify regular left module, minimal **nonzero left** ideals, and empty decomposition for zero ring; distinguish module sum from ring product. | Simple submodules of `_R R` are minimal nonzero left ideals. | `semisimple-ring-definition-decomposition` |
| L06-E13 | pp. 7-8 finite support and final directness prompt. | Use fixed finite support of 1, multiply from the left, show all r lie in that finite sum, then justify inherited directness. Add a correctly typed additive-map square. | `r=r1=Σre_i`; left ideals absorb `re_i`; any finite relation extends by zeros to the original direct sum. Vertical multiplication maps are additive, not asserted R-linear. | `finite-decomposition-unit`, `finite-decomposition-conclusion` |

## Inspected external verification

The Harvard Math 250 course note [*Characterizations of semisimple
modules*](https://people.math.harvard.edu/~elkies/M250.04/semisimple.html)
was inspected on 2026-10-26, specifically the three equivalent conditions and
maximal direct-subfamily/complement argument. This supports the equivalence
and complement mechanism under the declared usual unital convention. Our
slides provide their own complete relevant arguments and explicitly treat
one-sided quotient modules. No other external reference is claimed as used;
unfetched or search-only materials are not cited as verified.

## Editable proof diagrams and visual design

1. `complemented-quotient`: `M=N⊕N′→N′` projection, `M→M/N` quotient, induced
   isomorphism `M/N→N′`. Both paths send `n+n′` to `n′`.
2. `extension-does-not-split`: inclusion `N→S` and quotient `S→S/N` with the
   outer modules marked simple. The diagram does not claim a section or a
   complement; the displayed epsilon calculation proves neither exists.
3. `complement-comparison-map`: `N→B` with `theta=q_B^{-1}q_N`, and both
   isomorphisms to `M/C`. The triangle commutes because `q_B theta=q_N`.
4. `finite-decomposition-conclusion`: square of **additive group maps** with
   sum maps from the finite external sum to R, and left multiplication by a
   fixed r on each side. Domains/codomains are displayed; commutativity is
   exactly `rΣt_i=Σrt_i`. Vertical maps are expressly not assumed R-linear,
   which matters for noncommutative R.

All diagrams are editable TikZ in LTR contexts, with ordinary readable math.
Dense proofs split at construction/verification points, and the source's two
long elementary inclusions are compressed into their necessary argument.
Definitions precede use; no tiny text or automatic shrink is used. Wildcat
fonts, Persian direction, centered equations and proof alignment are retained.

### Source coverage: primary

| PDF page | Teaching frames | Source/mathematical audit | Decisions |
| --- | --- | --- | --- |
| 1 | `prerequisites`, `complemented-submodule-quotient` (three original labels retained as aliases) | Complemented theorem, setup and both intersection inclusions accounted for, with essential K≤N explicit. | E01-E02 |
| 2 | `complemented-submodule-quotient`, `complemented-quotient`, `extension-counterexample` | End of submodule proof, projection/quotient proof, and converse question retained. | E02-E04 |
| 3 | `extension-counterexample`, `extension-does-not-split`, later conclusion in `semisimple-module-definition` | Entire red counterexample verified with field hypothesis, both simple modules, nonsplitting, unique maximal ideal and nonsemisimplicity. | E04, E10 |
| 4 | `simple-submodule-cyclic`, `simple-submodule-complement`, `submodule-decomposition`, `submodule-decomposition-proof` | Full existence argument, corrected next theorem and start of its proof retained. | E05-E07 |
| 5 | `submodule-decomposition-proof`, `complement-comparison-map`, `semisimple-equivalences`, `sum-direct-complemented` | Both complementary decompositions, quotient comparison, three conditions and exact earlier implications accounted for. | E07-E08 |
| 6 | `sum-of-all-simple-submodules`, `semisimple-module-definition`, `modules-over-semisimple-ring-cyclic` | Sum-of-all-simples proof, definition/synonym and regular-module theorem with cyclic proof start complete. | E09-E11 |
| 7 | `modules-over-semisimple-ring-cyclic`, `modules-over-semisimple-ring-general`, `semisimple-ring-definition-decomposition`, `finite-decomposition-unit` | End of cyclic case, arbitrary module argument, ring definition, finite decomposition statement and support of 1 retained/checked. | E11-E13 |
| 8 | `finite-decomposition-unit`, `finite-decomposition-conclusion` | Left multiplication, equality with finite sum, directness and proof conclusion completed. | E13 |

## Author self-check and handoff

- [x] All eight source pages/items and both frozen questions accounted for.
- [x] Statements, hypotheses, left/right actions, necessary definitions and essential proofs independently checked.
- [x] Both questions resolved editorially with evidence and counterexamples; no mathematical claim left deferred.
- [x] Four useful editable diagrams checked against their actual maps/identities.
- [x] Isolated build and all rendered frames visually inspected.
- [x] Stable exact fingerprints handed to a separate final reviewer; author edits paused.
- [x] Independent review approved the unchanged stable draft; no substantive finding remains.

No remaining mathematical limitation identified by the author. This is not
independent approval. The stable draft is handed to `/root/reviewer` for
independent mathematics and all-page visual review. Author slide edits are
paused until findings are returned.

### Build, visual self-check and stable handoff

- `make lecture LECTURE=06` passes; 21 PDF pages (19 active content frames).
- Build log: `build/lecture-06.log`; command transcript: `build/author06-build.txt`. No overfull, missing-character or undefined-control warning found. Shared template direction/font messages were checked against actual rendering.
- All 21 pages inspected in four numbered sheets at 110 dpi. Individual full-size inspection additionally covered pages 4, 5, 6, 7, 9, 10, 11, 12, 15, 19, 20 and 21, including all four diagrams, repaired source claims, and dense/boundary frames. No clipping, overlap, missing glyph, math-direction defect or unreadable diagram found.
- Render evidence: `build/visual/lecture06/manifest.json`, `page-01.png` through `page-21.png`, `sheet-01.png` through `sheet-04.png`.
- All 19 active frames have source/editorial comments and unique lecture labels; 23 labels total including four stable historical aliases.
- Section SHA-256: `ca1093b0d7ece988afa951a0b1aa0c5c4e0366d07d8661638613b7f818ca19dd`.
- PDF SHA-256: `588adac1a7650294406a1307fbd0e78298e220764387af1edb2eca51e878fb6a`.
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`.

Only independent approval of these exact fingerprints permits final export.
No original lecture PDF, question record or root transcription was changed.

### Independent approval

On 2026-10-27 the coordinator reported independent approval in
`docs/reviews/06.md`. The reviewed section, PDF and configuration remain
unchanged at the recorded hashes. The coordinator owns final export and
commit. Later substantive edits reopen review.
