# Lecture 07: Hom, End and evaluation at one

- Status: `reviewed`.
- Author: `/root`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section7.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/07.md`.
- Preview: `build/lecture-07.pdf` (20 PDF pages, 18 content frames).
- Final export: `output/pdf/lecture-07-teaching.pdf`, only after separate approval.
- Section SHA-256: `4f15ef7f56217cc0b57e28db3763884373b5d1ff1d90e2faf3590a8751c41a25`
- PDF SHA-256: `00e15a636374526accff078eb2ac15fc524d0dacf70402d5444424e17019c9eb`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Source and scope

All eight actual images of `sources/lectures/07 Hom.pdf`, variant `primary`,
were inspected at150dpi. Page8 is blank and intentionally has no frame.
Source SHA-256: `33b34d66d21528b2b2b8d2ccc97aa4b32c63f7f28c16c9420e8d7cf207918d08`.
The frozen original lecture ledger and both questions in the frozen ambiguity
TeX were read via `git show BASE:...`. The full baseline slide source is retained
as inactive comments after the active rewrite. The immutable source and original
transcription/question PDFs are unchanged.

All source items remain: finite semisimple regular decomposition; additive Hom
and its commutative scalar structure; End and Schur; two finite-sum Hom
isomorphisms; exercises for the second proof and infinite families; the special
noncommutative action on Hom_R(R,M); evaluation and its proof. Opening material
intentionally overlaps06, because it appears on07p1. The exercises remain
exercises except nontrivial verifications essential before the next taught
claim (inverse linearity and multiplication order in the special action).

## Dependencies and conventions

- Unital left modules; locally commutative rings for pointwise Hom actions.
- 04: kernels/images, first isomorphism, external sums/products and finite
  support, especially `lec04:first-isomorphism` and `lec04:external-direct-sum`.
- 05: nonzero simple modules, `lec05:simple-definition`.
- 06: semisimple regular decomposition, `lec06:semisimple-ring-definition-decomposition`.
- No matrix/End/opposite-ring theorem from12 is used. The action is verified
  by evaluation on an arbitrary ring element, not by assuming a later result.
- End means all endomorphisms (Persian درون‌ریختی); Aut means invertible ones
  (خودریختی). Composition fg=f∘g. A division ring is nonzero, justified by
  id_M≠0 for a simple M.
- Labels `lec07:schur-lemma`, `lec07:hom-finite-sums`,
  `lec07:evaluation-isomorphism`, `lec07:semisimple-ring`,
  `lec07:finite-components` are preserved for08 and later dependencies.

## Baseline question dispositions

| Question | Editorial decision | Mathematical justification | Frames |
| --- | --- | --- | --- |
| L07-Q01, source p4 lower projections | Resolve with pi_i:M1⊕M2→M_i, pi_i(m1,m2)=m_i. Retain historical literal error in archived input; no user answer inferred. | These are typed R-linear coordinate projections, so pi_i∘f is defined for f:N→M1⊕M2. The copied Hom-domain projections cannot compose with f. Full forward/pair-map inverse proof now supplied. | hom-into-sum-map, hom-into-sum-linearity, hom-into-sum-surjectivity |
| L07-Q02, source p5 middle nonzero relation | Resolve with both component maps zero⇒f=0; display equivalent disjunction pi1 f≠0 or pi2 f≠0 when f≠0. | For every n, f(n)=(pi1f(n),pi2f(n)). Thus zero components force pointwise zero. The literal second equality cannot produce the source's contradiction. | hom-into-sum-injectivity |

These are autonomous mathematical edits permitted by the teaching edition,
not purported user resolutions of the historical transcription questions.
No approval-dependent wording remains in active teaching frames.

## Mathematical changes

| ID | Source / baseline issue | Essential edit and verification | Frame suffixes under lec07 |
| --- | --- | --- | --- |
| L07-E01 | p1 minimal ideals and finite support of1; directness left as why. | Name minimal NONZERO LEFT ideals; directness inherited by any selected subfamily via finite relations. R=0 uses empty decomposition. Include r=r1 and left-ideal closure in finite support proof. | semisimple-ring, finite-components |
| L07-E02 | p2 additive group assertion without verification. | Define zero/negative/addition pointwise; prove R-linearity of sums and additive closure, with remaining group axioms inherited pointwise. | hom-definition |
| L07-E03 | p2 scalar structure needs commutativity. | Isolate pointwise action to commutative R; show exact rs=sr step and verify associativity/unit and distributivities via N. No scalar structure claimed in general. | hom-commutative-action |
| L07-E04 | p3 End incorrectly named as automorphisms; multiplication order unstated. | Distinguish all endomorphisms from Aut, composition fg=f∘g, distributivities and identity. Aut is unit group. | endomorphism-ring |
| L07-E05 | pp3-4 Schur proof leaves inverse linearity/second part unproved. | Reconstruct nonzero map via kernel/image simplicity; prove inverse additive and scalar-linear by choosing preimages; derive both Hom criterion and nonzero division ring with id≠0. | schur-lemma, schur-proof |
| L07-E06 | p4 finite Hom decompositions. | State always additive-group isomorphisms, R-module ones only under commutativity. Distinguish finite sum/product from infinite case. | hom-finite-sums |
| L07-E07 | pp4-5 ill-typed projections and dependent draft proof. | Correct domains, show compositions linear, prove Psi additive and commutative scalar-linear. | hom-into-sum-map, hom-into-sum-linearity |
| L07-E08 | p5 wrong second zero/nonzero sign. | Direct kernel evaluation proves injectivity; equivalent nonzero-component contradiction displayed correctly. | hom-into-sum-injectivity |
| L07-E09 | p5 proposed surjection left unverified. | Construct Theta(g1,g2)(n)=(g1(n),g2(n)), verify linearity by coordinates and both inverse identities; conclude surjectivity. | hom-into-sum-surjectivity |
| L07-E10 | pp5-6 remaining exercises. | Preserve proof(ii) exercise with typed inclusion/restriction diagram and both infinite-family exercises. Retain products on Hom side and mention finite support/empty-family scope without solving exercises. | hom-out-of-sum, hom-infinite-families |
| L07-E11 | pp6-7 special action and remaining-axiom prompt. | Verify (r·f)(a)=f(ar) is left-linear; explicitly compute r·(s·f)=(rs)·f in the correct order and identity. Routine pointwise distributivity remains practice, with reason stated before use. | hom-ring-action, hom-ring-action-linearity |
| L07-E12 | p7 evaluation identity and inverse prompts. | Derive f(r)=rf(1) from r=r1, prove evaluation linear with special action, construct eta(m)=f_m with f_m(a)=am, verify linearity and both inverse identities. | evaluation-isomorphism, evaluation-bijectivity |

## References actually inspected

The author directly reconstructed all calculations and diagrams. As an
independent primary-source check, inspected [Romyar Sharifi, Abstract Algebra,
chapter13](https://math.ucla.edu/~sharifi/notes/algebra-ch13.html), Lemmas13.1.13
and13.1.14 (Schur: nonzero map between simple modules is an isomorphism and
endomorphism division ring), on2026-10-26. Only these precise statements are
cited as verification; later classification material on that page is not used.
The special Hom action is verified directly rather than attributed to a
reference not inspected for that action.

## Source-page coverage

| PDF page | Frame suffixes (lec07:) | Audit |
| --- | --- | --- |
| 1 | semisimple-ring, finite-components | Statement, regular left interpretation, minimal nonzero ideals, finite support of1, directness and zero boundary complete. |
| 2 | hom-definition, hom-commutative-action | Definition, additive group, commutative pointwise module structure and calculations complete. |
| 3 | endomorphism-ring, schur-lemma, schur-proof | End ring, multiplication, both Schur statements, essential kernel/image and inverse checks complete. |
| 4 | schur-proof, hom-finite-sums, hom-into-sum-map | Second Schur assertion completed; both finite-sum statements; projection correction Q01 explained editorially. |
| 5 | hom-into-sum-linearity, hom-into-sum-injectivity, hom-into-sum-surjectivity, hom-out-of-sum | Additivity/scalars, Q02 correction, coordinate inverse and inclusion maps complete. |
| 6 | hom-out-of-sum, hom-infinite-families, hom-ring-action | Source exercises retained; special action defined and well-definedness checked. |
| 7 | hom-ring-action-linearity, evaluation-isomorphism, evaluation-bijectivity | Action order/axioms, evaluation identity, both inverse identities and unitality complete. |
| 8 | no frame | Actual blank page inspected; intentional omission of no content. |

## Diagrams and author verification

Five editable LTR TikZ diagrams explain Schur's kernel/image factorization,
the typed projection fork, Psi/Theta inverse maps, restriction to the two
summands, and evaluation/inverse. Every arrow has the displayed correct
source/target and the surrounding calculations verify the commuting paths or
inverse identities. The restriction diagram supplements the source exercise
without solving it. Diagram-only footnotesize is used once for long Hom-object
labels; normal slide text is not shrunk.

- [x] All8 source images, frozen ledger and both ambiguity records inspected.
- [x] Every source item accounted for; exercises and overlap retained explicitly.
- [x] Noncommutative order and additive-versus-scalar conventions checked.
- [x] Zero module/ring, simple-module nonzero, finite support and empty-family cases checked.
- [x] Complete isolated build passes; no overfull, missing-character or undefined-control warnings.
- [x] All20 PDF pages inspected in four rendered sheets; all five diagram pages individually inspected (8,11,14,15,20).
- [x] Stable draft handed to separate reviewer with exact hashes; root edits paused.
- [x] Independent approval dated 2026-10-27; no correction required. All 20 pages and critical proofs separately checked.

Visual evidence: `build/visual/lecture07/manifest.json`. No clipping, collisions,
incorrect direction or unreadable math found. Shared theme bidi/cover-underfull
messages show no visible defect. Remaining mathematical limitations: none
identified by author. Independent approval is recorded in `docs/reviews/07.md` for the exact hashes above.
