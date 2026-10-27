# Lecture 08: Direct Sums

- Status: `reviewed`.
- Author: `/root/course_audit`.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section8.tex`.
- Independent final reviewer: `/root`, report `docs/reviews/08.md`.
- Reviewed export: `output/pdf/lecture-08-teaching.pdf` (coordinator exports after approval).

## Sources and scope

The author read all six actual source images at 150 dpi under
`build/source-pages/lecture-08/primary/`. Page 6 is entirely blank and receives
no content slide. Immutable source: `sources/lectures/08  direct sum.pdf`,
variant `primary`, SHA-256
`796cc3bffb70c79d82af73325e1948c2ee227e461146e11df85fd9b81e1c4e0d`.

The complete copied draft and frozen original ledger were read, together with
`git show BASE:docs/ambiguities/lecture08/main.tex`. The original active draft,
including its pending historical wording, is retained verbatim as comments
below the new active teaching frames. The teaching draft has 13 content
frames, 15 PDF pages including cover and divider.

Every source item remains: both proofs that a simple module over a unital
semisimple ring is isomorphic to a minimal left ideal; the finite list of
representatives; zero-Hom remark and converse question; sum universal property,
its complete constructive proof and converse; and product universal property
with its proof exercise. The latter exercise and the zero-Hom question remain
unsolved in the teaching slides. No topics were transferred to lecture 07.

## Dependencies and conventions

- Associative unital rings, unital left modules, no blanket commutativity.
  “Semisimple ring” here means the left regular module is semisimple.
  Simple modules and minimal left ideals are nonzero.
- `lec05:simple-classification` supplies the simple cyclic quotient;
  `lec05:simple-sum-complement` and lecture 06's complemented/semisimple
  equivalences supply the complement to its left ideal.
- With the lecture 07 author, the following labels were confirmed:
  `lec07:schur-lemma`, `lec07:hom-finite-sums`,
  `lec07:evaluation-isomorphism`, `lec07:semisimple-ring`, and
  `lec07:finite-components`.
- The Hom proof uses **additive-group** isomorphisms only. Evaluation at one
  is used after forgetting the special scalar action on `Hom_R(R,M)`;
  arbitrary `Hom_R(I_i,M)` spaces are not silently assigned pointwise
  R-module structures. The finite restriction decomposition's inverse is
  displayed explicitly, so the proof does not depend on an uncompleted
  exercise about Hom out of a sum.
- Canonical injections are `iota_i:M_i→S`, coordinate projections
  `pi_i:S→M_i`; hypothetical universal maps are `lambda_i:M_i→M`.
  This distinction makes each use of uniqueness visible.
- Composition is `fg=f∘g`. The reverse construction yields
  `phi:M→S` and `psi:S→M`, then proves `psi phi=id_M` **and**
  `phi psi=id_S` using the correct universal property for each domain.
- Infinite sums of maps are used only pointwise on finite-support elements.
  Linearity is checked on a common finite support; the scalar calculation
  does not assume scalar multiplication preserves the exact support.
- Empty-family cases remain valid: the actual direct sum/product is zero,
  and the universal-property proofs force any competing object to be zero.
  The zero ring has no nonzero unital simple module; its representative list
  is empty. Zero modules among the family members cause no problem.

## Baseline question disposition

| Issue | Source and historical record | Teaching decision and justification | Frames (`lec08:` prefix) |
| --- | --- | --- | --- |
| L08-Q01 | p. 5 top derives only `psi phi=id_M` before asserting invertibility. Frozen user reply on 2026-10-25 was exactly “put in questions PDF”; it was not a mathematical answer. | Resolved **editorially under the new teaching-edition authority**. Construct the same two maps; use uniqueness for the actual sum to prove the missing `phi psi=id_S`, in addition to uniqueness for M. Both typed identities are independently reconstructed. The frozen question artifact and historical reply are not edited or reinterpreted. | `reverse-construction`, `reverse-inverse-M`, `reverse-inverse-S` |

No remaining mathematical limitation or source-intent uncertainty affects the
teaching draft. No active pending-user-confirmation notice remains.

## Mathematical and pedagogical changes

| ID | Source problem/item | Teaching treatment | Frames (`lec08:` prefix) |
| --- | --- | --- | --- |
| L08-E01 | First simple-module proof, p. 1 | Specify nonzero minimal **left** ideal. Restrict the actual quotient map to the complement; explain surjectivity from `r=i+i'` and kernel `I∩I'=0`. | `simple-minimal-ideal` |
| L08-E02 | Second proof writes Hom decompositions as equalities and suppresses scalar type, p. 1 | Use additive-group isomorphisms; specify coordinate projections and the inverse finite sum of restrictions. Nonzero M forces one nonzero Hom group, so Schur applies. | `schur-proof` |
| L08-E03 | Finite-list corollary can be confused with finiteness of actual minimal ideals, p. 1 | State finitely many **simple isomorphism types**, represented by a fixed finite decomposition. Allow repetitions among the representatives and the empty list for the zero ring. | `finite-simple-types` |
| L08-E04 | Zero Hom spaces and converse question, p. 2 | Explain uniqueness of zero maps; preserve the source converse as an unsolved exercise, not a new theorem. | `zero-hom-question` |
| L08-E05 | Sum universal property and triangle, p. 2 | Every source/target and quantifier explicit; hypothetical `lambda_i` distinguished from actual coordinate inclusions. All arrows R-linear. | `direct-sum-universal-property` |
| L08-E06 | Natural maps, pp. 2-3 | Give component formulas, projection/inclusion identities, injectivity, and finite-support reconstruction before use. | `natural-maps` |
| L08-E07 | Induced sum and well-definedness, p. 3 | Finite sum with zero padding; prove additivity on the finite union of supports and scalar compatibility without a commutativity assumption. | `induced-map` |
| L08-E08 | Nonmatching summands “why?” and sum of maps, p. 3 | Compute `phi iota_j=f_j` from coordinate identities; explicitly distinguish pointwise finite sums from undefined infinite sums in Hom. | `induced-map-commutes` |
| L08-E09 | Uniqueness calculation, pp. 3-4 | Evaluate on finite-support decomposition; show transport from actual S to any isomorphic M by `lambda_i=h iota_i`, `phi_M=phi h^-1`. | `induced-map-unique` |
| L08-E10 | Two universal maps in converse, p. 4 | Explain which universal property gives each arrow and list its typing and triangle identity. | `reverse-construction` |
| L08-E11 | Missing second inverse, p. 5 top, Q01 | Separate the two uniqueness arguments and diagrams. One-sided inverse alone is not used to claim an isomorphism. | `reverse-inverse-M`, `reverse-inverse-S` |
| L08-E12 | Product theorem and proof exercise, p. 5 lower | Correctly point arrows into M and out to each factor. Preserve the two-direction proof as a source exercise; announce the empty case. | `product-universal-property` |

## Verification and references

The proofs are reconstructed from the actual handwritten pages with the prior
lecture dependencies above. In particular, the author independently checked:

- `q|_(I')` is a bijective R-linear map and therefore transfers simplicity.
- The finite Hom restriction map and `sum_i g_i pi_i` are inverse additive maps;
  no pointwise scalar commutation is needed.
- `phi` constructed by finite support is R-linear, agrees on every injection,
  and is the only such map. A left zero divisor can shrink support and does
  not affect the formula, since omitted terms are zero.
- Both converse compositions have the same restrictions as the relevant
  identity. Neither inverse identity is inferred solely from the other.
- The product theorem's exercise is mathematically valid: coordinate maps
  assemble into a tuple, and the same two-uniqueness mechanism gives its
  converse. The author did not put this exercise solution in the slides.
- The zero-Hom converse question admits nonzero counterexamples; it is not
  accidentally asserted in the surrounding discussion.

Primary reference actually inspected on 2026-10-26:
[Romyar Sharifi, Abstract Algebra, Chapter 5](https://math.ucla.edu/~sharifi/notes/algebra-ch05.html),
Definition 5.7.9 and Remark 5.7.10 (coordinate product, finite-support sum and
finite-family agreement). These verify the constructions' conventions. No
uninspected proof is attributed to this reference and none of its later free
module results is imported.

## Diagrams and visual decisions

Five editable TikZ diagrams use explicit `LTR`, `>=Stealth`, and readable
mathematical labels:

1. `direct-sum-universal-property`: `M_i→M→X` and `M_i→X` agree by the
   required identity; dashed arrow is the uniquely induced map `M→X`.
2. `reverse-construction`: `M_i→M`, `M_i→S`, with separately drawn opposite
   arrows `phi:M→S` and `psi:S→M`; both defining identities are written below.
3. `reverse-inverse-M`: `M_i→M→M` has labels `lambda_i`, `psi phi`, with
   shortcut `lambda_i`, showing the first restriction identity for uniqueness.
4. `reverse-inverse-S`: the separate `M_i→S→S` diagram uses `iota_i`,
   `phi psi` and shortcut `iota_i`, showing the missing second identity.
5. `product-universal-property`: `X→M→M_i` versus `X→M_i`; every arrow is
   reversed in the appropriate way relative to the sum universal triangle.

No diagram assumes injectivity of hypothetical universal maps before proof,
confuses a product with a sum, or uses an invalid composition. Two first-pass
mixed Persian/math lines were recast as ordinary prose and a clean membership
formula. All original teaching questions remain exercises; no proof diagram
reveals a gratuitous answer to those exercises.

### Source coverage: primary

| PDF page | Teaching frames (`lec08:` prefix) | Audit | Decisions |
| --- | --- | --- | --- |
| 1 | `simple-minimal-ideal`, `schur-proof`, `finite-simple-types` | Both proofs, the nonzero-Hom conclusion and finite representative list accounted for | E01-E03 |
| 2 | `zero-hom-question`, `direct-sum-universal-property`, start of `natural-maps` | Remark/question, quantified property, diagram and injections retained | E04-E06 |
| 3 | `natural-maps`, `induced-map`, `induced-map-commutes`, start of `induced-map-unique` | Projections, finite support, induced map, commutation and uniqueness setup complete | E06-E09 |
| 4 | `induced-map-unique`, `reverse-construction` | Pointwise uniqueness and both applications giving opposite arrows complete | E09-E10 |
| 5 | `reverse-inverse-M`, `reverse-inverse-S`, `product-universal-property` | Missing inverse supplied; product statement/diagram and source proof exercise retained | E11-E12; Q01 |
| 6 | No frame | Entire page blank, independently inspected by author | Intentional omission of blank page only |

## Author self-check and handoff

- [x] All six actual source images read; all content and blank page accounted for.
- [x] Mathematical hypotheses, map types, essential proof steps and boundary cases reconstructed.
- [x] Q01 resolved editorially with historical record preserved and justification recorded.
- [x] All five diagrams checked for correct arrows, labels and claimed identities.
- [x] Final build and all-page visual self-check recorded below.
- [x] Stable complete draft handed to independent reviewer with fingerprints.
- [x] Coordinator `/root` independently approved the unchanged draft on 2026-10-27; no fixes requested.

### Final author self-check and stable handoff (2026-10-26)

`make lecture LECTURE=08` passes. Preview: `build/lecture-08.pdf`, 15 pages.
Command output: `build/author08-build.log`; TeX log: `build/lecture-08.log`.
The final build has no overfull boxes, missing glyphs, undefined controls or
mathematical limitations. Existing unicode-math notices, underfull cover boxes
and the familiar endL/endR diagnostic pattern have no visible counterpart in
the inspected text. No shared configuration was edited.

Rendered with the bundled Python and
`scripts/review_pdf.py build/lecture-08.pdf --name author08 --dpi 125 --columns
2 --rows 2`. All 15 pages were inspected on four contact sheets. All five
diagram frames (PDF pages 7, 12-15) were inspected individually; revised Hom
and finite-type frames (PDF pages 4-5) were rechecked individually after the
final edit. Every equation, diagram, Persian paragraph and slide boundary is
legible, with no clipping or overlap. Evidence remains in
`build/visual/author08/manifest.json` and its page images.

- Section SHA-256: `ece40d57ec67b853e62c5d534ad17429cdec354e902cd86a17b08d9009063876`
- PDF SHA-256: `a1259cc4a5e77f57808b750269a7cc3d16b52aaf8d6555f103736377c5eec95a`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Coordinator `/root`, who did not author this lecture, independently approved
these unchanged fingerprints on 2026-10-27. The review covers all six source
pages, frozen Q01/history, all 15 rendered pages individually, all five diagrams
and critical mathematical reconstructions; no substantive finding remains.
See `docs/reviews/08.md`. Slides remain frozen; coordinator export is pending.
The author does not self-approve.
