# Lecture 12: Noetherian and Artinian rings

- Status: `reviewed`
- Author: `/root/author04`
- Author pass: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section12.tex`.
- Original source ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/12.md`.
- Frozen questions: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/ambiguities/lecture12/main.tex`.
- Independent final review: `docs/reviews/12.md` (separate reviewer required).
- Author preview: `build/lecture-12.pdf` (28 pages: cover, divider, 26 content frames).
- Final reviewed PDF: `output/pdf/lecture-12-teaching.pdf` (coordinator exports only after approval).
- Section SHA-256: `b4e9e04ac2fd5cdcaae3258bd24122772d998136ddddd6458d8432d8841c5a90`
- PDF SHA-256: `6416ae1608a4f4c9b322f942d103b109c6c00bff9884d01f506ca6c31d63b6a2`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Sources and coverage policy

The immutable primary source is `sources/lectures/12 Noetherian and Artinian
rings.pdf`, 12 pages, SHA-256
`4a5a48975012ad451021d9ce5aee23cc450cc062fa573bccaae01d2b46541348`.
Every actual handwritten page image was read individually at 150 dpi from
`build/source-pages/lecture-12/primary/page-01.png` through `page-12.png`.
The frozen ledger and complete three-question source were also read.
The original 28-frame transcription is preserved, fully commented, after the
active teaching lecture as historical editorial evidence.

All source subjects are retained: left/right chain definitions, matrix rings,
Hilbert's coefficient proof, the failure of its Artinian analogue, matrices of
maps, opposite rings, regular-module endomorphisms, and the stated forward
Artin–Wedderburn theorem. No source result is deferred or intentionally omitted.
Source why-prompts inside taught proofs are completed. No separate source
exercise is converted into an unrelated topic or expanded syllabus. The matrix
converse for a single size is retained as the stronger precise form of the
source's additional remark. The Artinian warning receives a minimal example.

Historical question records remain unchanged in the reference edition. Their
mathematical issues are resolved editorially here; these resolutions are not
represented as user replies or certainty about the lecturer's implicit intent.
No provisional/approval notice remains in active slides.

## Dependencies and conventions

- All rings in this lecture are associative and unital; left modules are
  unital. Commutativity is not assumed. The zero ring remains allowed except
  in the explicitly nonzero statement of Artin–Wedderburn.
- Left/right Noetherian and Artinian definitions are distinguished. The
  unqualified ring adjective means the condition holds on both sides.
- Lecture 10, `lec10:noetherian-criteria` and
  `lec10:noetherian-maximal-family`: ACC is equivalent to the maximal
  condition for nonempty families of submodules. Applied to the regular left
  module, this supplies the maximal coefficient ideal, not a maximal proper
  ideal of R.
- Lecture 11, `lec11:regular-module-criterion` and
  `lec11:direct-sum-criterion`: a left Noetherian/Artinian ring gives the
  corresponding condition on every finitely generated unital left module.
  These results are proved there using finite sums and quotients, not this
  lecture's matrix or Hilbert theorem; there is no circular dependency.
- Lectures 04/07/08: finite direct sums, inclusions/projections, additive Hom,
  endomorphism rings and Schur's lemma. Stable supporting labels include
  `lec07:endomorphism-ring`, `lec07:schur-lemma`, `lec07:schur-proof`,
  `lec08:schur-proof`, and `lec08:natural-maps`.
- Lecture 06, `lec06:semisimple-ring-definition-decomposition`,
  `lec06:finite-decomposition-unit`, and
  `lec06:finite-decomposition-conclusion`: the regular left module of a
  unital semisimple ring is a finite internal direct sum of minimal nonzero
  LEFT ideals. Only this module decomposition is imported.
- Multiplication in End is `fg=f∘g`, with g acting first. Every Hom entry is
  an additive group of R-linear maps. No pointwise R-action on general Hom
  is used. Matrix rows are targets and columns are sources.
- Ordinary R[x] has a CENTRAL variable x, and coefficients are written on the
  left. Every ideal in the Hilbert argument is LEFT. No skew-polynomial or
  unrestricted noncentral extension is claimed.

## Baseline question dispositions

| Issue | Source evidence and editorial resolution | Verification / frames |
| --- | --- | --- |
| L12-Q01 | pp. 2–5: ambiguous N, omitted constant case, low-degree list begins at 1, and unspecified ideal side. Define phi_d for all d≥0 by bounded-degree coefficient extraction, explicitly phi_0(I)=I∩R. All ideals are left; x is central. Complete induction down to constants. Choose the common stopping point including ell and every d=0,…,k−1, with m=ell when k=0. | Direct proof below; inspected R1 verifies the commutative coefficient method, while the displayed left/central proof establishes the actual broader claim. `hilbert-statement` through `hilbert-conclusion`. |
| L12-Q02 | p. 11 says a zero Z-module is zero as an unspecified R-module. Retain only additive-group Hom vanishing. Every component map S_j→S_i is zero by Schur, hence every map E_j→E_i is zero. This suffices for block diagonality. | No scalar action on Hom is required. General pointwise multiplication is not assumed to preserve R-linearity. `endomorphism-matrix`, `off-diagonal-vanishing`, `block-product`. |
| L12-Q03 | p. 10 says only semisimple, but invokes 1 and regular-module End. Explicitly use the course's unital left convention; state the nonzero case with k,n_i≥1 and treat zero separately by the empty product. Grouping is a MODULE ISOMORPHISM, transferred to a ring isomorphism of End by conjugation. | Finite support of 1 and End evaluation at 1 were proved before use; inspected R2 checks the structure proof and opposite convention. `regular-endomorphism`–`regular-bijectivity`, `artin-wedderburn`–`artin-wedderburn-conclusion`. |

All three are mathematically resolved in this edition, without a live question
or inferred user response. No remaining mathematical limitation is identified.

## Mathematical and pedagogical decisions

Frame names below abbreviate the `lec12:` prefix.

| ID | Source problem/location | Edited formulation and essential argument | Verification | Frames |
| --- | --- | --- | --- | --- |
| L12-E01 | p. 1 side/convention introduction; later composition implicit. | Define both sides; unqualified ring means both sides. Announce unital left modules and fg=f∘g. Use End for all endomorphisms. | Shared conventions; regular left submodules are precisely left ideals. | `chain-definitions` |
| L12-E02 | p. 1 two why-prompts in matrix argument. | Define scalar action rA=(rI_n)A, identify R^(n²), and prove a matrix left ideal is closed under this action. | Scalar inclusion is a unital ring homomorphism; use lecture 11's finitely generated criterion. | `matrix-chain-conditions` |
| L12-E03 | p. 2 fixed-size converse asserted by chains. | Prove M_n(I) left-ideal closure entrywise and reflect inclusion/equality by the (1,1) matrix. Covers ascending and descending chains. | Noncommutative factors remain in order a_ik b_kj. Requires n≥1. | `matrix-single-size` |
| L12-E04 | p. 2 Hilbert statement and unspecified ideals. | Central x explicit; arbitrary ascending chain of LEFT ideals with weak inclusions. | This is ordinary R[x]; no commutative hypothesis on R is needed for the supplied proof. | `hilbert-statement` |
| L12-E05 | p. 2 coefficient definition not robustly explained for cancellation. | Include zero and all d≥0; bounded-degree formula. Prove subtraction and left scalar closure even when the leading degree drops. Prove both degree and ideal monotonicities. | rf may cancel its leading coefficient, but the definition permits coefficient zero; xf uses central x. | `leading-coefficients` |
| L12-E06 | pp. 2–3 reduction ends without constant justification. | Full induction on actual degree, base d=0, choose g with the same nonzero leading coefficient, reduce f−g. | Nonnegative degrees cannot decrease indefinitely; no zero-polynomial degree is assigned. | `coefficient-comparison` (alias `degree-reduction`) |
| L12-E07 | p. 3 maximal selection and high-degree inference compressed. | Nonempty family C of all coefficient ideals has a maximal MEMBER by the Noetherian maximal condition; two monotonicities show every d≥k,s≥ell equals it. | Maximal member is not asserted to be a maximal proper ideal. | `maximal-coefficient-ideal` |
| L12-E08 | pp. 3–4 joint index stabilization. | Editable square displays inclusions along both indices; every vertex contains C and belongs to the same family, hence equals C. | Canonical inclusions compose identically. All node degrees/positions are valid for i,j≥0. | `high-degree-stabilization` |
| L12-E09 | pp. 4–5 low-degree list omits 0 and common index lacks full boundary. | Stabilize d=0,…,k−1; m=max({ell}∪{s_d}); compare every coefficient ideal then the actual ideals. k=0 and R=0 explicit. | Finite maximum exists even with an empty low-degree set because {ell} remains. | `low-degree-stabilization` (alias `hilbert-conclusion`) |
| L12-E10 | p. 5 Artinian analogue merely rejected. | Add a field F and strictly descending (x^d) in F[x], with degree proof of strictness. | F is Artinian; F[x] is not. This justifies the source warning with no new theorem. | `artinian-polynomial-warning` |
| L12-E11 | p. 5 matrix target displayed without explicit operations. | Define typed entries Hom(M_j,M_i), composition product and identity before asserting the ring isomorphism. | Each summand is M_j→M_k→M_i; associativity/distributivity come from additive composition. | `endomorphism-matrix` |
| L12-E12 | pp. 5–7 projection identities used as why-prompt. | Define sigma(f)_ij=pi_i f iota_j; diagram displays actual source/target path. Evaluate coordinate projections to prove sum iota_j pi_j=id and diagonal identities. | Every arrow is R-linear; the curved path is exactly the composite above it. | `natural-coordinate-maps` |
| L12-E13 | p. 6 ring-homomorphism calculation. | Preserve sum/product proof with intermediate index k and explicitly verify the identity. | The inserted sum iota_k pi_k acts on M; product order matches fg=f∘g. | `matrix-homomorphism` |
| L12-E14 | pp. 6–7 separate component contradiction and preimage calculation. | Replace with one explicit tau(F)=Σiota_i f_ij pi_j and compute both sigma tau and tau sigma. | Two-sided inverse proves both injectivity and surjectivity; all-zero modules included. | `matrix-injectivity`, `matrix-surjectivity` (same frame) |
| L12-E15 | p. 7 opposite definition. | Define star, show associativity, unit, double opposite, and unchanged inverses in a division ring. | Evaluate factor order directly. | `opposite-ring` |
| L12-E16 | p. 8 two different products could be confused. | Check transpose multiplicativity ENTRY BY ENTRY, with usual matrix product in the domain's BA and opposite-entry matrix multiplication in the target. | Both entries are Σ b_jk a_ki; no invalid ordinary transpose identity is used. | `opposite-transpose`, `transpose-product` (same frame) |
| L12-E17 | pp. 8–9 regular-module theorem and terse kernel claim. | Define rho_a(r)=ra; prove LEFT linearity. Recover every endomorphism from g(1), with rho_a(1)=a giving injectivity. | Explicit evaluation inverse and zero ring included; unit use visible. | `regular-endomorphism`, `regular-bijectivity` |
| L12-E18 | p. 9 composition convention. | Evaluate rho_a rho_b(r)=rba; editable diagram records rho_b first, then rho_a, equal rho_ba. | a star b=ba, exactly the source-domain product. | `regular-product` |
| L12-E19 | p. 10 missing explicit convention and zero boundary. | State unital semisimple R≠0, positive finite sizes and k≥1; zero ring uses empty product. | The source teaches the forward structure theorem; no converse or uniqueness theorem is inserted. | `artin-wedderburn` |
| L12-E20 | p. 10 writes R equal to copies of representatives. | Begin with internal LEFT ideals, then choose module isomorphism u:R→⊕S_i^(n_i), not equality of those submodules. | Finite regrouping and selected component isomorphisms construct u. | `simple-grouping` |
| L12-E21 | pp. 10–11 transfer to block End implicit. | Supply conjugation c_u(f)=ufu^−1, inverse and product check; correctly type block entry Hom(E_j,E_i). | Distinguishes module isomorphism u from the resulting ring isomorphism of End. | `block-endomorphisms` |
| L12-E22 | p. 11 unjustified R-module Hom phrase. | Prove off-diagonal vanishing by each simple-source/simple-target component; state only additive-group zero. | Schur and coordinate reconstruction; Q02 resolved without an R-action. | `off-diagonal-vanishing` |
| L12-E23 | p. 11 diagonal division rings. | D_i=End(S_i), nonzero identity, invertible nonzero endomorphisms; matrix multiplication uses precisely composition in D_i. | Schur's lemma and the proved typed-matrix theorem. | `diagonal-division-rings` |
| L12-E24 | p. 12 block-product identification. | Explicit map from block diagonal matrices to their tuple; bijective and componentwise operation preserving. | Cross terms vanish by Q02's repaired statement. | `block-product` |
| L12-E25 | p. 12 final opposite passage compressed. | Explain isomorphism on opposites and componentwise opposite product; diagram applies transpose in every factor; rename Delta_i=D_i^op. | Division-ring opposite already justified; final result is a ring isomorphism to R, not merely to R^op. | `artin-wedderburn-conclusion` |

## Reconstructed author mathematical self-check

1. **Matrix conditions.** Scalar restriction through r↦rI_n is multiplicative
   even when r is noncentral. All n² elementary matrices generate the left
   R-module. Closure of a left matrix ideal under rI_n is enough; it need not
   be a two-sided ideal. Conversely M_n(I) is left because every entry of AB
   is a sum of left multiples of entries of B. The single-entry matrix
   reflects strictness and equality. n=1 works; n=0 is not asserted.
2. **Hilbert coefficients.** For d=0 the quantified lower coefficient list is
   empty and phi_0(I)=I∩R. Left multiplication may lower degree, hence the
   explicit zero in the definition is essential. The need for constants is
   real: I=(x)⊂J=F[x] have the SAME phi_d=F for every d≥1 but different phi_0
   and are unequal. The proof explicitly covers that failure. Central x
   preserves the left-written coefficients under x multiplication.
3. **Degree reduction.** Chosen g has degree exactly d because its leading
   coefficient agrees with the nonzero leading coefficient of f. f−g is in J
   and is either zero or strictly lower degree. The induction base handles a
   constant, and zero is separately in I. No division by coefficients,
   commutativity or domain assumption is used.
4. **Stabilization.** ACC applies to all left ideals, so the nonempty family
   has a maximal member; it need not itself be a chain. For d≥k,s≥ell,
   inclusions put C inside another member, forcing equality. Only finitely
   many remaining degrees must be stabilized. The common index includes
   ell as well as degree zero. k=0 and the zero ring cause no empty-maximum
   or nonexistent-leading-coefficient argument.
5. **Typed matrices.** f_ik g_kj composes on M_k; reverse order would not even
   be typed for unrelated modules. The coordinate identity is verified on
   elements, not merely assumed. tau(F) is a finite sum of endomorphisms.
   The two inverse calculations isolate f_ab and reconstruct f exactly.
   Each zero Hom is a one-element additive group; no scalar multiplication
   on Hom is required for the matrix-ring structure.
6. **Opposite orders.** Associativity is checked by c(ba)=(cb)a. Transpose
   entries on both sides are Σb_jk a_ki. Right multiplication satisfies
   rho_a rho_b=rho_ba. As a countercheck, over M_2(F), a=E12,b=E21 gives
   ba=E22 whereas ab=E11, so replacing R^op by R in this map fails.
   Evaluation at 1 proves both uniqueness and existence of the right factor.
7. **Wedderburn.** Finiteness comes from lecture 06's finite support of 1,
   not an unstated Noetherian assumption. Grouping the actual simple left
   ideals chooses a module isomorphism; conjugation is checked before using
   it as a ring isomorphism. Schur kills every off-diagonal simple component,
   and therefore every larger off-diagonal block. Each D_i is nonzero since
   S_i≠0. Block diagonal multiplication is componentwise; opposite of the
   product reverses each component product; each transpose has the stated
   typed domain. Delta_i is D_i^op, so the final expression has the correct
   order. R=0 gives an empty product separately. No ring-product equality of
   particular LEFT ideals, converse theorem, or uniqueness result is assumed.

## Actually inspected external verification references

**R1.** The Stacks Project, [Section 10.31, tag 00FM](https://stacks.math.columbia.edu/tag/00FM),
Lemma 10.31.1, polynomial-ring portion of its proof, inspected 2026-10-27.
This checks the **commutative special case** of the leading-coefficient,
ascending-chain and degree-reduction method. It is not cited as a proof for
arbitrary noncommutative left ideals; the left/central argument is fully
reconstructed above and on slides. Its localization, formal-series and other
results are not added to the lecture.

**R2.** MIT OpenCourseWare, 18.706 Noncommutative Algebra, Spring 2023,
[Lecture 02: Semisimple Modules, Socles, Artinian Rings, Wedderburn's Theorem](https://ocw.mit.edu/courses/18-706-noncommutative-algebra-spring-2023/mit18_706_s23_lec02.pdf),
Theorem 2.10 and proof, printed pp. 7–8 (PDF pp. 2–3), inspected 2026-10-27.
This checks finiteness from 1, grouping simple isomorphism classes, the End
block product, and the opposite-ring conclusion. The lecture's converse,
socles and subsequent simple-ring theorem are outside this source lecture's
scope and are not imported. Our proof uses explicit module/conjugation
isomorphisms and the entrywise transpose check rather than copying equality
notation from a reference.

No search-only, failed-fetch or uninspected reference is claimed as evidence.

## Editable proof diagrams and visual design

1. `high-degree-stabilization`: square of canonical coefficient-ideal
   inclusions along increasing degree and chain position. Both paths are
   the same inclusion; every vertex equals the maximal member C. It shows
   why infinitely many high degrees are controlled simultaneously.
2. `natural-coordinate-maps`: M_j→M→M→M_i with iota_j, f, pi_i, plus the
   direct curved composite f_ij. Every arrow is R-linear with the displayed
   domain/codomain. It fixes the row/column order before multiplication.
3. `regular-product`: R→R→R, rho_b followed by rho_a, plus rho_ba. The
   elements below show r→rb→(rb)a=r(ba); the arrows are endomorphisms of the
   regular LEFT module, although their formulas multiply on the right.
4. `artin-wedderburn-conclusion`: directed chain from double opposite of R
   through opposite product, product of opposites and component transposes.
   Every arrow is the ring isomorphism already justified in the proof.

All four diagrams are editable TikZ in LTR contexts. Dense baseline proofs
are grouped by one mathematical purpose per frame, with nearby continuations.
No tiny text or shrink is used. The shared Wildcat font, Persian prose,
centered math and normal-direction formulas are retained.

### Source coverage: primary

| PDF page | Teaching frames (prefix lec12:) | Complete source / mathematical accounting | Decisions |
| --- | --- | --- | --- |
| 1 | `chain-definitions`, `matrix-chain-conditions` | Left/right and unqualified definitions, matrix theorem and forward proof; both source why-prompts supplied. | E01–E02 |
| 2 | `matrix-single-size`, `hilbert-statement`, `leading-coefficients`, `coefficient-comparison` | Fixed-size converse, Hilbert statement and chain, coefficient ideals and comparison lemma; left/central/zero conventions explicit. | E03–E06 |
| 3 | `coefficient-comparison` / `degree-reduction`, `maximal-coefficient-ideal`, `high-degree-stabilization` | Full degree reduction, maximal coefficient member, high-degree stabilization retained and justified. | E06–E08 |
| 4 | `high-degree-stabilization`, `low-degree-stabilization` / `hilbert-conclusion` | Joint quadrant, finite low-degree chains, common index; degree zero and empty low-degree list repaired. | E08–E09 |
| 5 | `hilbert-conclusion`, `artinian-polynomial-warning`, `endomorphism-matrix`, `natural-coordinate-maps` | Hilbert conclusion, Artinian warning with minimal counterexample, matrix theorem and natural map retained. | E09–E12 |
| 6 | `natural-coordinate-maps`, `matrix-homomorphism`, `matrix-injectivity` | Coordinate identity, sum/product proof; source injectivity contradiction replaced by stronger explicit inverse check. | E12–E14 |
| 7 | `matrix-surjectivity`, `opposite-ring` | Source preimage double sum and projection identities retained in tau; opposite definition checked. | E14–E15 |
| 8 | `opposite-transpose` / `transpose-product`, `regular-endomorphism` | Transpose theorem with two product conventions checked entrywise; regular-module map and linearity. | E16–E17 |
| 9 | `regular-endomorphism`, `regular-product`, `regular-bijectivity` | Right multiplication, sum, product order, injection and surjection all complete. | E17–E18 |
| 10 | `artin-wedderburn`, `simple-grouping`, `block-endomorphisms` | Theorem, finite simple LEFT-ideal decomposition, grouping via module isomorphism, End transfer. | E19–E21 |
| 11 | `block-endomorphisms`, `off-diagonal-vanishing`, `diagonal-division-rings` | Typed blocks, Hom vanishing only additively, Schur and diagonal division matrices. | E21–E23 |
| 12 | `block-product`, `artin-wedderburn-conclusion` | Explicit block-product isomorphism, opposite/product/transpose passage and division-ring renaming. | E24–E25 |

## Build, visual self-check and stable handoff

- `make lecture LECTURE=12` passes, 28 PDF pages (26 active content frames).
  Log: `build/lecture-12.log`; command transcript: `build/author12-build.txt`.
  No overfull box, missing character or undefined-control warning is present.
  Existing shared unicode-math/font/bidi messages were checked against output.
- All 28 pages were inspected in the five numbered sheets. Every content
  page 3–28 was additionally inspected individually at full render size;
  cover/divider were checked in the sheets. All four diagrams, source
  transitions, continuation frames, equations and Persian/Latin directions
  are readable. No clipping, overlap or unreadable labels were found.
- Render evidence: `build/visual/lecture12/manifest.json`, `page-01.png`
  through `page-28.png`, and `sheet-01.png` through `sheet-05.png`.
- Each active frame has an exact source comment and a matching editorial ID.
  All original stable labels remain, with shared-frame aliases for merged
  reduction, low-degree conclusion, inverse and transpose frames.
- The exact section/PDF/configuration fingerprints at the start of this
  record bind the stable handoff. No further author slide edits are made
  while independent review is active. Original reference files are unchanged.

## Author checklist

- [x] All 12 source pages, frozen ledger and Q01–Q03 read/accounted for.
- [x] Scope retained; all essential definitions and proof steps present.
- [x] Left/right conventions, factor order, zero/empty cases challenged.
- [x] Every baseline question resolved editorially with explicit justification.
- [x] Four editable diagrams checked for maps, domains and identities.
- [x] Isolated build and all rendered frames visually inspected.
- [x] Stable draft and exact fingerprints handed to separate final reviewer.
- [x] Independent final approval recorded; no correction was requested.

No mathematical limitation remains identified. `/root/reviewer` independently
approved the exact stable draft on 2026-10-27, without a correction. Slides and
PDF remain frozen; the coordinator handles final export.

### Independent final approval (2026-10-27)

`docs/reviews/12.md` approves the exact section/PDF/configuration fingerprints
above. The separate reviewer `/root/reviewer` inspected every source page and
Q01–Q03, reconstructed the Hilbert boundaries and noncommutative multiplication
orders, and checked all 28 rendered pages and four diagrams. No mathematical
or visual finding required correction. This status/checklist update changes
only this editorial record; the approved section/PDF are unchanged.
