# Lecture 16: Nakayama's lemma and exact sequences

- Status: `reviewed`
- Author: `/root/author04`
- Author pass: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section16.tex`.
- Frozen ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/16.md`.
- Frozen questions: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/ambiguities/lecture16/main.tex`.
- Separate final reviewer: `/root`; report `docs/reviews/16.md`.
- Author preview: `build/lecture-16.pdf`, 24 pages (cover, divider, 22 content frames).
- Final reviewed export: `output/pdf/lecture-16-teaching.pdf` (coordinator only, after approval).
- Section SHA-256: `c2bc46f796b76d749d76088c7e5f558747cb303eefdcfaa0aaf9834c04735799`
- PDF SHA-256: `17b0fdd77f2e3c21deaf2e94424eaa322c767bed26a055d897270bb485b81d03`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Source and full scope

Primary source: `sources/lectures/16 Nakayama Lemma and Exact sequences .pdf`,
9 pages, SHA-256
`1a8bfe1208eeed690dcce216944a612fed7da21b7678246b340e9c469216a9b8`.
All nine actual handwritten page images were read individually at 150 dpi from
`build/source-pages/lecture-16/primary/page-1.png` through `page-9.png`.
The frozen ledger and entire two-question source were read as well.
The baseline transcription is preserved fully commented after the active
lecture as historical evidence; original reference files and question PDFs
have not been changed.

All source items are retained: Nakayama with a LEFT ideal, minimal-generator
proof and both why-prompts, quotient corollary, exactness definitions and all
four standard examples, the three short-five assertions and complete chases,
isomorphic sequences, all three splitting conditions and four implications,
and the split exact definition/direct-sum conclusion. No source item is
omitted or deferred. Why-prompts inside taught proofs are supplied; there is
no independent source exercise needing an unsolicited solution.

## Dependencies, order and local conventions

- R is associative unital; modules are unital LEFT modules throughout.
  Commutativity is never assumed. The zero ring is permitted: its only
  unital module is zero, already covered by the first step of Nakayama.
- A left ideal I gives the submodule IM of finite sums a_i x_i, including
  the empty sum. Left closure follows from r(a_i x_i)=(ra_i)x_i and ra_i∈I.
  This differs from the merely additive quotient for a right ideal in
  lecture 20; no two-sidedness of I is added here.
- Lecture 15 stable prerequisites, confirmed with its author and read in the
  active draft: `lec15:radical-annihilators`, `lec15:radical-consequences`
  (J_l two-sided), `lec15:unit-criterion`,
  `lec15:unit-criterion-proof` (two-sided units), and
  `lec15:left-right-equality` (J_l=J_r=J(R)). These proofs precede radical
  nilpotence/Hopkins–Levitzki and do not use Nakayama. In particular the unit
  proof explicitly obtains u=u(tx)=(ut)x=x. Lecture 03's commutative unit
  criterion remains an exercise and is not used as a proved dependency.
- Lecture 04 quotient maps, kernel/image, isomorphism theorem and internal
  direct sums; lecture 08 natural injections/projections and finite sum
  maps. The exactness, short-five and splitting definitions/proofs are
  introduced here before their use in lectures 17–20.
- Composition fg=f∘g, with g acting first. Every diagram is of actual
  R-linear maps with displayed domains and codomains. A sequence isomorphism
  includes both square identities, not just three isolated module
  isomorphisms. A section is a RIGHT inverse of the quotient map; a
  retraction is a LEFT inverse of the injection.

## Baseline question dispositions

| Issue | Source location and editorial resolution | Justification / frames |
| --- | --- | --- |
| L16-Q01 | p. 5 red injectivity chase writes g(m)=n after n∈Im f, with f:M→N, g:N→K. Replace the ill-typed preimage by f(m)=n. Remove all dependent pending-confirmation notices from later applications. | The image definition forces f(m)=n; then the left square reads phi alpha(m)=beta f(m). The complete injectivity proof is reconstructed, not assumed from the typo. `five-injective-preimage` / `five-injective-end`, all later five/splitting applications. |
| L16-Q02 | p. 1 begins with t summands but its substituted coefficient ends at k, the number of generators. Keep i=1,…,t for the initial expansion, j=1,…,k for generators, and a_j=Σ_{i=1}^t r_i alpha_ij. | Distributivity fixes the sum and its factor order. The two-sided RADICAL, rather than the merely left I, absorbs multiplication on the right. `nakayama-coefficients`, `nakayama-contradiction`. |

Both are mathematical editorial resolutions, not user answers or claims about
implicit handwriting intent. No live question or answer gate is needed.
The frozen separate questions remain historical evidence outside this edition.
No provisional notice or active AMBIGUITY marker remains in the teaching slides.

## Editorial decisions

Frame names below abbreviate `lec16:`.

| ID | Source problem / page | Teaching formulation and completed argument | Verification | Frames |
| --- | --- | --- | --- | --- |
| L16-E01 | p. 1 broad ring/module setting and undeclared IM. | Unital left convention, finite-sum IM and its left closure, explicit recall of the radical's two-sidedness/unit criterion before the theorem. I remains left. | Lecture 15 dependencies read and checked; no commutativity or determinant proof imported. | `nakayama` |
| L16-E02 | p. 1 minimal generators, zero case unstated. | Separate M=0, choose least nonnegative generator count, then k≥1 and m_1≠0. Pass IM=M to J(R)M=M. | A zero generator could be deleted; the empty set generates only zero. | `nakayama-minimal` |
| L16-E03 | p. 1 summation discrepancy and marginal two-sidedness. | Explicit independent i/t and j/k ranges; a_j=Σr_i alpha_ij in the given order. All a_j lie in J(R). | Full finite substitution; Q02 resolved by its actual indices. | `nakayama-coefficients` |
| L16-E04 | p. 1 two why-prompts and deletion. | Use u=1−a_1 unit; m_1=Σ(u^−1 a_j)m_j. Explicit k=1 empty sum. Explain a_1≠1 in the hypothetical nonzero case. | Two-sided unit criterion; no reordered noncommutative factors. | `nakayama-contradiction` |
| L16-E05 | p. 2 quotient-action equality compressed. | Evaluate q on finite sums to establish q(IM)=I(M/N)=(IM+N)/N; apply Nakayama only to M/N. | M itself need not be finitely generated. | `nakayama-quotient` |
| L16-E06 | p. 3 exactness phrased without its position. | Exact AT B, elementwise kernel-preimage meaning, gf=0, general finite exactness at interior positions only. | Definitions give every stated equality; endpoint obligations are not silently added. | `exact-at-middle` |
| L16-E07 | p. 3 mono/epi remarks and short exact definition. | Establish both endpoint iff statements and the complete three-condition short-exact criterion. | Unique zero maps have image zero or full kernel respectively. | `exact-mono-epi`, `short-exact-definition` (same frame) |
| L16-E08 | p. 3 integer and submodule examples. | Name inclusion and quotient, choose n≥1 for cyclic notation, prove kernel/image and injectivity/surjectivity; N=0,M included. | Direct checks from quotient construction. | `short-exact-examples` |
| L16-E09 | p. 4 mono/epi examples. | Name each inclusion/quotient and verify exactness at the middle. | No domain/codomain is conflated with image. | `mono-epi-examples` |
| L16-E10 | p. 4 short five lemma diagram. | Editable LTR diagram and the two square identities, followed by all three assertions. | All maps typed M→N→K and M'→N'→K'. | `short-five-lemma` |
| L16-E11 | pp. 4–5 injectivity chase typo. | Fully reconstruct: beta(n)=0 ⇒ gamma g(n)=0 ⇒ g(n)=0 ⇒ f(m)=n ⇒ phi alpha(m)=0 ⇒ m=n=0. | Uses gamma and alpha injectivity and phi injectivity from the bottom exact row. Q01 resolved. | `five-injective-preimage`, `five-injective-end` (same frame) |
| L16-E12 | p. 5 surjective chase initial choices. | Lift psi(n') through gamma, then through g; identify the correction term n'−beta(n) in Im phi. | Gamma and g surjectivity explicitly separated. | `five-surjective-choices` |
| L16-E13 | p. 6 surjectivity conclusion and part iii. | Lift correction m' through alpha and show n'=beta(n+f(m)); infer bijectivity for isomorphic endpoints. | Every preimage has the right domain; inverse of a bijective linear map is linear. | `five-surjective-end`, `five-isomorphism` (same frame) |
| L16-E14 | p. 6 isomorphic short sequences. | Definition includes the commuting squares; diagram and both identities stated. | Sequence compatibility is stronger data than a bare middle-module isomorphism. | `equivalent-sequences` |
| L16-E15 | p. 7 splitting statement. | Explicit sides of inverses and named section/retraction; condition iii is an isomorphism of SEQUENCES. | Keeps the source's arbitrary endpoint isomorphisms rather than assuming them identities. | `splitting-lemma` |
| L16-E16 | p. 7 section produces lambda. | Define lambda(m,n)=phi(m)+h(n), justify linearity, and show diagram with identity endpoints. | Standard direct-sum row exact; bottom is given. | `split-right-map` |
| L16-E17 | pp. 7–8 both square computations. | Evaluate lambda i_1 and psi lambda; use psi phi=0 and psi h=id. Apply proved short five lemma. | Both squares checked before the isomorphism conclusion. | `split-right-squares` |
| L16-E18 | p. 8 arbitrary sequence isomorphism to section. | Retain theta,eta,T diagram and construct h=eta i_2 T^−1. Compute psi h=id. | Right endpoint correction T^−1 is necessary for the particular psi. | `split-equivalence-right`, `split-right-inverse` (same frame) |
| L16-E19 | p. 8 inverse diagram gives retraction. | Keep the same downward theta,eta notation; from eta i_1=phi theta derive eta^−1 phi=i_1 theta^−1, then g=theta pi_1 eta^−1. | Direct calculation gives g phi=id. Equivalent to the source's inverse-diagram eta_1^−1 pi_1 eta_2 after renaming eta_1=theta^−1, eta_2=eta^−1. | `split-left-inverse` |
| L16-E20 | p. 9 retraction gives lambda-prime. | Define lambda'(k)=(g(k),psi(k)), prove linearity, show normalized endpoint diagram. | Both components have correct codomains. | `split-left-map` |
| L16-E21 | p. 9 square argument merely referred backward. | Supply lambda' phi(m)=(m,0) and pi_2 lambda'=psi, then short five lemma; list all completed implications. | Essential omitted argument is now visible. | `split-left-squares` |
| L16-E22 | p. 9 split definition and external direct-sum conclusion. | Add internal compatible decomposition K=phi(M)⊕h(N), with generation by k−h psi(k) and zero intersection by applying psi. | h injective from psi h=id; complement is to the prescribed image, not an arbitrary isomorphic copy. | `split-exact-definition` |

## Reconstructed author self-check

- **Nakayama, noncommutative order.** I can be merely left because the proof
  uses IM=M⇒J(R)M=M before multiplying radical elements on the right by
  alpha_ij. J(R)'s two-sidedness supplies r_i alpha_ij∈J(R); using only I's
  left closure at that point would be invalid. The subsequent multiplication
  is on the LEFT by (1−a_1)^−1, so coefficients are u^−1 a_j. No determinant,
  commutative action on Hom, or later projectivity result is used.
- **Generator boundary.** M≠0 forces k≥1 and R≠0 under the unital action.
  Minimality rules out m_1=0. At k=1 the deleted list is empty and m_1=0,
  giving the same contradiction; at M=0 the argument stops immediately.
  In the nonzero hypothetical case, a_1=1 would make a unit u equal zero,
  impossible. The actual proof uses the unit criterion, not merely a_1≠1.
- **Quotient corollary.** Image of IM under q is exactly the displayed
  finite-sum I action on M/N in both directions. Thus the quotient, not M,
  is the finitely generated module to which the lemma applies. N=M and
  the zero quotient are valid boundary cases.
- **Exactness.** The finite sequence has conditions only at its intermediate
  positions. Adding initial/terminal zero gives the injection/surjection
  conditions precisely. All four source examples have their maps named and
  kernel/image equalities checked; n=1 is the zero cyclic quotient. Empty
  or zero submodules do not invalidate any example or proof.
- **Short five.** Reconstructed both chases from the two exact rows, not
  merely from their displayed composition zero. For injectivity, phi is
  injective from its initial zero and f(m)=n is forced by Im f. For
  surjectivity, gamma lifts psi(n'), g lifts k, exactness gives m', and
  alpha lifts m'; then n+f(m) maps to n'. All maps and subtraction terms
  lie in their declared objects. The isomorphism case follows only after
  both directions are established.
- **Splitting.** Lambda has the right domain M⊕N and satisfies lambda i_1=phi,
  psi lambda=pi_2. Lambda' has the reverse domain and satisfies lambda' phi=i_1,
  pi_2 lambda'=psi. Both are linear and both use short five with identity
  endpoints. For arbitrary sequence isomorphisms, eta i_1=phi theta and
  psi eta=T pi_2 give h=eta i_2 T^−1 and g=theta pi_1 eta^−1. To challenge
  the inverse order, take the canonical Q-vector-space sequence with
  theta=2, T=3, eta=diag(2,3): the formulas recover the actual inclusion
  section and first projection. An erroneous theta^−1 in g would produce
  one quarter of the required identity. Thus retaining the source's
  opposite-direction names without tracking them would be unsafe.
- **Compatible complement.** Every k differs from h psi(k) by an element
  of ker psi=phi(M). An element in phi(M)∩h(N) is zero after applying psi;
  h is injective. Hence K=phi(M)⊕h(N), with h(N) a complement to the
  prescribed image. For M=0, N=0 or all modules zero, all formulas remain
  valid (identity on zero is the zero map).

## Actually inspected references

**R1.** The Stacks Project, [Lemma 10.20.1, tag 00DV](https://stacks.math.columbia.edu/tag/00DV),
parts (2) and (4), and the proof paragraph applying the lemma to M/N,
inspected 2026-10-27. This checks the **commutative special cases** of
Nakayama and the quotient corollary. Its determinant proof and additional
localization/nilpotence forms are not imported into the noncommutative
lecture; our generator-deletion proof is reconstructed in full above.

**R2.** Robert Gardner, East Tennessee State University,
[IV.1. Modules, Homomorphisms, and Exact Sequences](https://faculty.etsu.edu/gardnerr/5410/notes/IV-1.pdf),
Definition IV.1.16 and standard examples, pp. 12–13, and Lemma IV.1.17
(short five lemma), p. 14, inspected 2026-10-27. This confirms the stated
definitions and three assertions for general modules. The two chases and
splitting calculations were independently reconstructed; the note's later
five/snake lemma material is not added to the course.

No uninspected reference or search-only result is claimed as evidence.

## Editable diagrams and design

Five editable TikZ-CD diagrams, all in LTR contexts:

1. `short-five-lemma`: exact rows M→N→K and M'→N'→K', vertical alpha,beta,gamma;
   both square identities are stated and used in the chases.
2. `equivalent-sequences`: the same shape used to define the extra compatible
   data of an isomorphism of sequences, before the splitting theorem.
3. `split-right-map`: natural direct-sum sequence mapped to the prescribed
   sequence by id_M,lambda,id_N; both squares evaluated on the next frame.
4. `split-equivalence-right`: arbitrary theta,eta,T sequence isomorphisms,
   making the endpoint correction T^−1 in the section construction visible.
5. `split-left-map`: prescribed sequence mapped to the direct-sum sequence
   by id_M,lambda',id_N, with both squares supplied on its continuation.

The repeated diagrams teach distinct map directions rather than replacing
proofs. All domains, codomains and compositions were checked. Dense baseline
fragments and approval notices were replaced by proof-sized connected frames.
No tiny font or shrink is used. Shared Persian style and normal-direction math
are retained.

### Source coverage: primary

| PDF page | Teaching frames (prefix lec16:) | Full source accounting / repair | Decisions |
| --- | --- | --- | --- |
| 1 | `nakayama`, `nakayama-minimal`, `nakayama-coefficients`, `nakayama-contradiction` | Statement with left I, minimal generators, expansion and marginal two-sidedness, both why-prompts, unit and deletion complete; t/k repaired. | E01–E04 |
| 2 | `nakayama-quotient` | Quotient corollary and action proof retained; only quotient finite generation required. | E05 |
| 3 | `exact-at-middle`, `exact-mono-epi`, `short-exact-definition`, `short-exact-examples` | All definitions, endpoint remarks and both canonical examples retained and checked. | E06–E08 |
| 4 | `mono-epi-examples`, `short-five-lemma`, `five-injective-preimage` | Both mono/epi examples, full diagram, three assertions and beginning of injectivity. | E09–E11 |
| 5 | `five-injective-preimage` / `five-injective-end`, `five-surjective-choices` | Full injectivity with f(m)=n repair, and lifting/correction start for surjectivity. | E11–E12 |
| 6 | `five-surjective-end` / `five-isomorphism`, `equivalent-sequences` | Completion, part iii, definition/diagram of sequence isomorphism. | E13–E14 |
| 7 | `splitting-lemma`, `split-right-map`, `split-right-squares` | Three conditions, lambda, diagram and both square computations. | E15–E17 |
| 8 | `split-right-squares`, `split-equivalence-right` / `split-right-inverse`, `split-left-inverse` | Short-five application, arbitrary endpoint corrections for section and retraction; inverse notation reconciled. | E17–E19 |
| 9 | `split-left-map`, `split-left-squares`, `split-exact-definition` | Lambda', both previously omitted square checks, short-five application, split definition and compatible internal/external sum conclusion. | E20–E22 |

## Build, visual self-check and handoff

- Final `make lecture LECTURE=16` passes: 24 pages, 22 active content frames.
  Logs: `build/lecture-16.log`, `build/author16-build.txt`.
  No overfull box, missing character or undefined-control warning occurs.
  Existing shared unicode-math/font/bidi diagnostics were checked against
  the rendering and show no content defect.
- All 24 rendered pages were checked in four numbered sheets. Every content
  page 3–24 was additionally inspected individually, including every diagram,
  all math continuations and the final wording changes. Cover/divider were
  checked in the sheets. Persian/Latin direction, labels, margins and proof
  equations are legible, with no clipping, overlap or missing glyph.
- Evidence: `build/visual/lecture16/manifest.json`, `page-01.png` through
  `page-24.png`, and `sheet-01.png` through `sheet-04.png`.
- There are 22 active source comments, 22 matching editorial IDs, 26 unique
  stable labels (all baseline labels retained, plus `split-left-squares`),
  and five diagrams. Merged frames retain original label aliases.
- Exact fingerprints at the top bind this final author draft. Slide edits
  are paused during the separate final review. No original reference file
  or shared configuration/progress file was edited.

## Author checklist

- [x] All nine handwritten pages, frozen ledger and Q01–Q02 accounted for.
- [x] Source scope retained; definitions and all essential proofs completed.
- [x] Unit prerequisites checked before use, without circular dependencies.
- [x] Left/right factor order, domains, endpoint corrections and zero cases checked.
- [x] Both baseline issues resolved editorially with full justifications.
- [x] All five diagrams and all 24 rendered pages inspected.
- [x] Stable exact fingerprints handed to the separate final reviewer.
- [x] Independent final approval recorded; no correction was required.

No mathematical limitation remains identified. The separate final reviewer
`/root` approved this exact stable draft on 2026-10-27 without correction.
Slides/PDF remain frozen; the coordinator handles final export.

### Independent final approval (2026-10-27)

`/root`, separate from the author, approved the exact three fingerprints above
in `docs/reviews/16.md`. The review read all nine handwritten pages and both
frozen questions, reconstructed Nakayama, both short-five chases and the
arbitrary-endpoint splitting formulas, and inspected all 24 rendered pages
and all five diagrams. No mathematical or visual correction was required.
This update changes only the editorial status/checklist; approved slides and
PDF remain unchanged.
