# Lecture 20: Bimodules, tensor actions and associativity

- Status: `reviewed`.
- Author: `/root`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section20.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/20.md`.
- Preview: `build/lecture-20.pdf`, 38 PDF pages / 36 content frames.
- Final reviewed PDF: `output/pdf/lecture-20-teaching.pdf`, pending independent approval.

## Sources and scope

All 13 actual handwritten pages of `sources/lectures/20 tensor product 2.pdf`,
variant `primary`, were read at 150 dpi from this edition's working renders.
Source SHA-256: `21eed06c57c14128c6bb4a0ade5eb88d0cd804de92f390412f8caefa8d5bdae5`.
Read the entire frozen ledger and active/commented baseline section. The frozen
ledger records no question project, and git confirms there is no lecture20
question TeX at the baseline. Absence of historical questions does not certify
mathematics: this pass identifies and fixes substantive sidedness/proof gaps.
The entire starting slide source remains as inactive comments after the edit.
Original transcription slides, original records and immutable PDF are unchanged.

All subjects remain: bimodules and twisted-matrix counterexample, both induced
tensor actions and maps, commutative bilinearity and linear universal property,
both unit isomorphisms, the two rational tensor examples, failure of initial
injectivity, quotient by a right ideal, finite cyclic formula and associativity.
The source's essential proof prompts are completed. In particular the analogous
right-action/unit proofs and associator inverse are constructed rather than
asserted on raw pure symbols. No unrelated tensor theorem is imported.

## Dependencies and conventions

- Associative unital rings; unital left/right/bimodule actions, with all sides
  displayed. General tensors are abelian groups; a scalar action must first
  be constructed using a bimodule. No commutativity is implicit.
- 19: balanced (خطی میانی / موازنه) universal property into abelian groups;
  pure tensors generate; negative terms may be absorbed into a factor;
  induced tensor homomorphisms; Q tensor_Z Q is Q; right exactness. The source
  explicitly recalls that rational result, so its proof remains a declared
  19 prerequisite. The Prüfer exercise remains an exercise. The cyclic gcd
  exercise remains an exercise in lecture 19; lecture 20 itself states and
  proves the same gcd formula as its own source corollary on page 10.
- 16: exactness and short exact sequences. 01/04: quotient groups/modules,
  Bezout, third isomorphism. No flatness theorem or later course result is used.
- Composition fg=f composed with g. The twisted matrix right action is
  X dot Z=Z transpose X over real matrices; its order is checked explicitly.
- Over commutative R, ar=ra supplies the right action before ar appears in
  the bilinear definition. This is separately verified as a bimodule action.
- For a MERE RIGHT ideal I, IM denotes the ADDITIVE SUBGROUP of all finite
  sums i_t m_t. It is not presumed a left submodule (unlike earlier uses with
  a left/two-sided ideal). M/IM is an abelian group and the general quotient
  theorem is only an additive isomorphism. For two-sided I, its natural left
  module quotient and induced tensor left action do exist. The source's
  commutative case is retained as a sufficient special case.
- Boundary checks: zero modules/rings, I=0, I=R, empty finite sums, modulus1,
  nonzero field in matrix witnesses, identity scalar in unit isomorphisms.

## Baseline issues and editorial decisions

There are no L20-Qxx baseline questions. The following independent edits
resolve the mathematics without inventing source intent or user answers.
Frame suffixes below have prefix `lec20:`.

| ID | Source issue / location | Completion, justification and frames |
| --- | --- | --- |
| L20-E01 | p1 bimodule convention and morphisms | Both unit actions, explicit commuting identity and two-sided morphism definition. `bimodule`. |
| L20-E02 | p1 matrix actions/incompatibility asserted | Verify twisted right associativity/unit/distribution; use X=I2,Y=E12,Z=E11 to give unequal E12 and0, not merely unevaluated noncommuting expressions. `matrix-actions`, `matrix-incompatibility`. |
| L20-E03 | pp2-3 pure calculations used on full tensors | Recall finite pure generation and absorption of signs; distinguish equality of existing homomorphisms from constructing a well-defined map. `pure-generators`. |
| L20-E04 | pp2-3 left tensor action/maps | Alpha_s is biadditive and balanced using the actual bimodule identity. Universal L_s yields L_sL_t=L_st, L_(s+t)=L_s+L_t, L_1=id; addition in x follows because L_s is additive. Extend S-linearity of f tensor g from generators. `left-tensor-action`, `alpha-balanced`, `left-module-axioms`, `left-tensor-morphism`. |
| L20-E05 | p4 right theorem proof merely analogous | Beta_s(cr,d)=c tensor r(ds)=c tensor (rd)s. Prove (xs)t=x(st), identity/distribution and induced h tensor k right-linearity, extending from generators. `right-tensor-action`, `right-action-proof`. |
| L20-E06 | p5 ar notation used without right action | Define ar=ra over commutative R and check order/compatibility. State both additivities and f(ra,b)=r f(a,b)=f(a,rb), hence balance. `bilinear-map`. |
| L20-E07 | p5 linear universal property | Use additive universal map, prove R-linearity via biadditivity/pure generation, and derive linear uniqueness from additive uniqueness. Diagram labels the nonlinear product map and linear factor separately. `linear-universal-property`. |
| L20-E08 | pp6-7 sides/second unit proof left implicit | First iso R tensor_R B→B is left-linear; inverse b→1 tensor b and both identities. Second A tensor_R R→A is RIGHT-linear: balanced multiplication, a→a tensor1, scalar order and both identities proved. Keep Q examples with distinct bases. `unit-isomorphisms`, `unit-map-linear`, `unit-inverse`, `right-unit-proof`, `rational-examples`. |
| L20-E09 | p8 initial exactness | Multiplication by2 is injective before tensoring; f tensor1 kills all generators. Unit isomorphism proves its domain nonzero. Square defines both vertical mu maps and zero bottom arrow. `exactness-example`, `noninjective-tensor-map`, `exactness-square`. |
| L20-E10 | p8 quotient theorem has a right ideal | Define (R/I)_R correctly and IM as finite-sum additive subgroup. State general ADDITIVE quotient, commutative module special case. `quotient-tensor`. |
| L20-E11 | p8 danger of using a nonexistent module quotient | For field F and R=M2(F), last-row-zero I is a right ideal; M=R gives IM=I, but E21E11=E21 outside I. Thus no natural left quotient in general. Explain two-sided closure separately. `quotient-additive-warning`. |
| L20-E12 | p9 balancing prompt | r-r' in I kills difference modulo additive IM; both additivities and f((r+I)s,m)=rsm=f(r+I,sm) checked BEFORE invoking universality. `quotient-well-defined`. |
| L20-E13 | pp9-10 kernel calculation | Keep source surjection/kernel proof. Distinguish the two finite lists r_i,m_i and a_t,y_t, absorb r_i by balance into (1+I), use membership in IM, then a_t+I=0. `quotient-kernel-setup`, `quotient-injective`. |
| L20-E14 | p10 commutative linear claim | Establish IM left-stable and R/I bimodule first, then phi(s((r+I) tensor m))=srm+IM. Same calculation justified for two-sided I as an explicit editorial observation. `quotient-linear`. |
| L20-E15 | p10 cyclic formula | Set m,n>=1,d=gcd(m,n); explain mZ+nZ=dZ by Bezout and third isomorphism. d=1 gives zero. `cyclic-tensor`. |
| L20-E16 | p11 iterated tensor sides | Explicit actions r(b tensor c)=rb tensor c and (a tensor b)s=a tensor bs from proved theorems make H and L defined. `associativity`. |
| L20-E17 | pp11-13 forward associator | Fixed-c balanced map gives an ACTUAL group map Tbar_c; define f(x,c) through that map, ensuring presentation independence. Verify both additivities and S-balance; universal property gives Phi:L→H explicitly. `fixed-c-map`, `fixed-c-balanced`, `associativity-second-map`, `associativity-additivity`, `associativity-s-balance`. |
| L20-E18 | p13 inverse merely analogous | Fixed-a U_a(b,c)=(a tensor b) tensor c is biadditive and S-balanced, hence Ubar_a on B tensor_S C. Define G(a,y) through it, independent of y presentation. `associator-inverse-first`. |
| L20-E19 | p13 inverse's second stage omitted | G additive in y automatically; additive in a via equality on pure y; R-balance G(ar,b tensor c)=G(a,r(b tensor c)) extends by additivity. Only then define Psi:H→L by universality. `associator-inverse-second`. |
| L20-E20 | p13 inverse identities on raw symbols | Phi and Psi are already homomorphisms; compute both identities on triple pure generators, justify that nested tensors are generated by those, conclude full inverses. `associator-inverse`. |

No external reference is claimed: the author reconstructed these calculations
and counterexamples directly from the supplied source and prior course results.
No source-version uncertainty, deferred proof or remaining mathematical
limitation identified in this draft. Independent acceptance is still required.

## Source-page coverage

| Page | Teaching frame suffixes | Accounting |
| --- | --- | --- |
| 1 | bimodule, matrix-actions, matrix-incompatibility | Definition, separate left/right structures and explicit failure of compatibility. |
| 2 | pure-generators, left-tensor-action, alpha-balanced | Left action, morphism statement, both additivities and balance; generator recall supplies logical scope. |
| 3 | pure-generators, left-module-axioms, left-tensor-morphism | Universal action map, all unital module axioms, induced S-linearity. |
| 4 | right-tensor-action, right-action-proof | Dual theorem and full short proof, preserving product order. |
| 5 | bilinear-map, linear-universal-property | Canonical right action, definition and linear universal property with uniqueness. |
| 6 | unit-isomorphisms, unit-map-linear, right-unit-proof | Both unit statements; balanced multiplication and left linearity. |
| 7 | unit-inverse, right-unit-proof, rational-examples | First inverse/compositions, full second proof, both rational base examples retained. |
| 8 | exactness-example, noninjective-tensor-map, exactness-square, quotient-tensor, quotient-additive-warning | Exactness failure and nonzero domain; right-ideal theorem with necessary additive qualification. |
| 9 | quotient-well-defined, quotient-kernel-setup, quotient-injective | Complete representative/balance proof, surjection, kernel membership and start of vanishing calculation. |
| 10 | quotient-injective, quotient-linear, cyclic-tensor | Finish kernel, establish valid module structures, cyclic quotient chain and Bezout. |
| 11 | associativity, fixed-c-map | Both induced actions, iterated groups, theorem and fixed-c additivity. |
| 12 | fixed-c-balanced, associativity-second-map, associativity-additivity | R-balance, actual universal map, presentation-independent second stage and both additivities. |
| 13 | associativity-s-balance, associator-inverse-first, associator-inverse-second, associator-inverse | S-balance/Phi, complete two-stage inverse, both identities and nested generation. |

No source item is omitted. The commutative specialization and abelian-group
scope match the source; the extra subgroup definition prevents a false inference.
The essential source prompts on pp9/12 are answered as proof completions, not
left as requirements to obtain user replies.

## Diagrams and self-check

Four editable TikZ diagrams in explicit LTR show: the linear universal triangle;
right unit/inverse; the zero map under two unit isomorphisms; associator/inverse.
All arrows have correct groups/modules and their formulas/paths are verified.
The pure product A×B triangle does not claim that tau is a homomorphism of its
product group. Dashed arrow is the unique linear factor. The exactness square
never labels the zero map injective. Inverse maps are asserted only after
well-defined universal constructions.

- [x] All 13 handwritten pages, frozen ledger and baseline slide blocks inspected.
- [x] Every source item accounted for, including analogous proofs and prompts.
- [x] All sides/actions, representative independence, balances and inverse identities checked.
- [x] Additive IM counterexample, zero/ring/unit and finite positive-modulus cases checked.
- [x] First isolated build passes: 38 PDF pages, no overfull/missing/undefined warning.
- [x] All 38 pages visually read in ten sheets; shared font/math/RTL and diagram layouts legible.
- [x] Four diagrams and critical pages 12, 14, 18, 22, 24, 28, 35-38 individually checked; final changed pages 6, 19, 22, 24, 35 and 38 rechecked after final build.
- [x] Exact final fingerprints recorded and stable handoff to /root/reviewer on 2026-10-27; author edits paused.
- [x] Independent approval by `/root/reviewer` on2026-10-28; no correction required.

Rendering evidence: `build/visual/lecture20/manifest.json`. Final additions
explicitly define the square's mu and the nonzero field in the right-ideal
counterexample, and name Phi when its universal map is first obtained.
Independent final review and lecture19 prerequisite verification passed.

The final archive reconstruction is byte-for-byte equal to the frozen input.
A formula escaping that comment block during an intermediate edit produced one
stray page; it was removed before the final handoff. The final 36 active frames
produce exactly 38 PDF pages, and the render manifest matches the current PDF.
This page-count/archive check supplements the all-frame visual review.

Stable 19 prerequisite labels communicated by its author: `lec19:tensor-definition`,
`lec19:balanced-map`, `lec19:universal-property`, `lec19:induced-map`,
`lec19:composition`, `lec19:q-tensor-q-map`, `lec19:q-tensor-q-kernel`,
`lec19:right-exactness`. Active 20 references the first and rational-example map.
19's separate final review passed, and its exact prerequisite labels resolve in the combined deck.

- Section SHA-256: `05580b763d2d3b75bdfbf31a750e347983a71f14aa778ccd14fa44a2424f625e`
- PDF SHA-256: `56b7dca1424a5de5c8a24c83708979f4078e222a39ac165fc41c859b1253a088`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Integration metadata correction (2026-10-28): the exercise boundary above
now distinguishes lecture 19's exercise from lecture 20's own proved gcd
corollary. No slide, proof, dependency or PDF changed.

## Independent acceptance

The separate final reviewer `/root/reviewer` approved the stable lecture on
2026-10-28 without a required correction; see `docs/reviews/20.md`. All13
actual source pages, all38 rendered pages, four diagrams and the complete
two-stage associator/inverse constructions were independently checked. The
approved fingerprints above are unchanged. Final export is the exact reviewed
PDF at `output/pdf/lecture-20-teaching.pdf`.
