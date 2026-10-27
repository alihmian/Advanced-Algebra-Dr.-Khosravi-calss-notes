# Lecture 13: Length of a Module

- Status: `reviewed`
- Author: `/root/course_audit`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section13.tex`.
- Independent final reviewer: `/root` (coordinator, who did not author this lecture); report `docs/reviews/13.md`.
- Preview: `build/lecture-13.pdf`, 30 PDF pages: cover, section divider and 28 content frames.
- Final reviewed export: `output/pdf/lecture-13-teaching.pdf`, pending independent approval and coordinator export.

## Sources and scope

All eight actual handwritten images of the immutable `primary` source
`sources/lectures/13 Length of a Module.pdf` were read at 150 dpi in
`build/source-pages/lecture-13/primary/`. Source SHA-256:
`5749e66cabff6cd47f47053f09cdb2576bc399eaef11ac25101c015c0d6b883d`.
The complete frozen ledger, Q01 and its question TeX, and all copied active
slides were inspected. The 475-line baseline slide draft is preserved
verbatim as comments after the new active frames. No original root-edition
file or immutable source was edited.

The teaching rewrite retains all source subjects: weak series, refinement,
factors, composition series, simple-sum and integer examples, length,
proper-submodule inequality, equal composition lengths and refinement,
simple powers, equivalence with both chain conditions, subquotients,
eventual image/kernel results and Fitting's lemma. It completes essential
proofs while distinguishing editorial additions from literal handwriting.
The Z exercise remains unsolved. The trivial induction-base prompt and the
kernel-chain prompt are retained; the Schur prompt is posed and then its
essential contradiction is completed to finish the taught corollary. No
full factor-multiset uniqueness theorem is imported under the source's
Jordan-Hölder heading.

## Dependencies and conventions

- Rings are unital and associative; modules unital left modules. No
  commutativity is assumed. Hom decompositions are isomorphisms of additive
  groups, not unsupported R-module isomorphisms.
- `lec04:first-isomorphism`: intersection factors, projections, induced
  quotient maps. Kernels and images are submodules. Composition powers use
  `fg=f∘g` and `f^0=1_M`.
- `lec05:submodule-correspondence` (proved in the independently approved
  review correction L05-R01), `lec05:maximal-quotient-simple`, and
  `lec05:simple-definition`: intermediate quotient submodules and their
  preimages, simple factors and the nonzero convention.
- `lec07:schur-lemma`, `lec07:hom-finite-sums`, and the additive-group
  finite restriction argument also supplied in `lec08:schur-proof`:
  finite Hom decomposition and the essential nonzero projection.
- `lec11:noetherian-extension`, `lec11:artinian-inheritance`,
  `lec11:artinian-simple-submodule`: inheritance to subquotients and minimal
  nonzero factors. Lecture 10 supplies ACC/DCC definitions.
- Internal order: weak/strict series -> zero convention -> minimal composition
  length -> intersection-factor construction -> strict proper-submodule
  inequality -> bound for all strict chains -> equal composition lengths and
  refinement -> simple powers -> finite length iff ACC+DCC -> eventual
  image/kernel calculations -> persistence -> exact length bound -> Fitting.
- No additivity-of-length theorem, full Jordan-Hölder factor uniqueness, or
  later lecture result is assumed. The length bound is obtained directly
  from the earlier proper-submodule argument.
- Boundary cases checked: zero series/length, repeated terms and zero factors,
  empty simple direct sum, proper submodule N=0, positive simple-power
  exponents, zero module in ACC+DCC, nonzero quotient before choosing a simple
  submodule, power zero and the zero ring.

## Baseline question disposition

This is an autonomous mathematical resolution under the teaching-edition
policy, not an invented user answer or claim about source intent.

| Source issue | Editorial resolution | Justification | Frames (`lec13:` prefix) |
| --- | --- | --- | --- |
| L13-Q01, p. 8 statement/proof | Resolved as E23-E26: retain the exact exponent n=ℓ(M), supply its missing bound, and preserve the source's eventual-power argument as well. | I_(r+1)=f(I_r), K_(r+1)=f^−1(K_r) imply persistence after an equality. If no equality occurs among the first n+1 steps, a chain has n+1 strict inclusions, contrary to the proved length bound. Thus both chains stabilize by n, giving I_n=I_(2n), K_n=K_(2n), and the earlier element arguments apply at n. n=0 is separate. | `stabilization-persistence`, `fitting-statement`, `fitting-length-bound`, `fitting-stabilization` |

## Mathematical and pedagogical changes

Frame names below inherit the prefix `lec13:`. Every active frame has its
source-page and matching editorial-ID comments.

| ID | Source location/problem | Edited formulation and essential completion | Verification / frames |
| --- | --- | --- | --- |
| L13-E01 | General series/refinement, p. 1 | Permit equal terms, define strict series and refinement through appearing submodules, explicitly delete repetitions before strict-length arguments. | Deletion leaves the same set of distinct submodules; zeros cannot be simple factors. `series-refinement` |
| L13-E02 | Composition definition, p. 1 | Nonzero simple factors force strictness; state length-zero composition series for zero. | The empty list of factors satisfies the definition. `composition-series` |
| L13-E03 | Finite simple direct sum, p. 1 | Define partial sums and give the coordinate projection, kernel and factor isomorphism. | Nonzero summands ensure strict inclusions; empty sum checked. `simple-sum-example` |
| L13-E04 | Z9 and Z examples, p. 1 | Type the Z3→A isomorphism and quotient reduction; preserve the Z question as an exercise. | Well-defined modulo 3/9, onto and injective; factors simple. `integer-examples` |
| L13-E05 | Length definition, p. 2 | Justify existence of minimum, ℓ(0)=0 and zero characterization; recall transport under an isomorphism with inverse. | Nonnegative integer minimum; zero-step series only has endpoint 0. `length-definition` |
| L13-E06 | Intersections may repeat, p. 2 | State zero-or-simple factor strategy and explicitly remove repeated intersections. | Every surviving step corresponds to one nonzero original factor. `proper-submodule-length` |
| L13-E07 | Natural map and image, pp. 2-3 | Give map, kernel and induced injection, plus quotient/inclusion square. | Both paths send x to x+M_(i−1); image zero or the simple target. `intersection-factors` |
| L13-E08 | All images nonzero contradiction, pp. 3-4 | Use surjectivity of the actual quotient map, lift x+M_(i−1) to t in M_i∩N, then x−t∈M_(i−1)⊆N. At least one repeated intersection yields ≤n−1 surviving factors. | Abstract isomorphism alone is not used to infer equality. `zero-image-induction`, `proper-length-proof-end` |
| L13-E09 | Source's Jordan-Hölder heading, p. 4 | State precisely equal composition lengths and strict-reduction refinement. | Does not assert uniqueness of the simple-factor multiset. `jordan-holder` |
| L13-E10 | Strict-series bound, p. 4 | Length strictly increases at each step. Extend an arbitrary finite strict chain by 0/M as needed. | ≤n strict inclusions; minimum composition length then forces all lengths equal. `composition-length-proof` |
| L13-E11 | Refinement by insertion, p. 5 | Delete repeated terms first; a nonzero nonsimple factor has 0<U<B/A. Pull U back to A<L<B. Bound the number of insertions. | Correspondence gives strict endpoints, insertion preserves all original distinct submodules. `refinement-proof` |
| L13-E12 | Simple-power corollary, p. 5 | Require m,n≥1 and specify finite direct-sum powers. Explain the excluded double-zero case. | S^0=T^0=0 gives no constraint on simple types. `simple-powers` |
| L13-E13 | Transported series, p. 5 | Give induced factor isomorphism and inverse via h^−1; compare the two composition lengths in T^n. | Well-defined cosets and inverse identities follow from h/h^−1. `transported-series` |
| L13-E14 | Hom/Schur “why?”, p. 5 | Use additive groups; complete the essential contradiction by the nonzero projection T^n→T. | Precomposition with h is invertible; if S≄T all right Hom groups vanish, whereas π_1 is nonzero. `simple-powers-hom` |
| L13-E15 | Finite length implies ACC/DCC, p. 6 | Extract n+1 strict steps from an allegedly nonstabilizing chain and apply the strict-chain bound. | Both ascending and descending directions handled; M=0 explicit. `finite-length-chain-conditions` |
| L13-E16 | Construct minimal quotient factors, p. 6 | Choose minimal NONZERO submodule only in a nonzero Artinian quotient, then take its preimage. If M is not reached, construction remains strict forever, contradicting ACC. | Does not mistake zero for a simple minimal submodule or stabilization at a proper endpoint. `chain-conditions-converse` |
| L13-E17 | Submodule/quotient corollary, p. 6 | Use both inherited chain conditions and the proved equivalence. | Does not assume an unproved length-additivity formula. `finite-length-subquotients` |
| L13-E18 | Eventual image/kernel statements, p. 6 | Introduce I_r,K_r, f^0 and positive eventual exponents; state validity for all sufficiently large powers. | Distinguish separate ACC/DCC hypotheses. `eventual-image-kernel` |
| L13-E19 | Image stabilization, p. 7 | Show descending inclusion, choose a positive threshold and derive I_a=I_(2a) for every later a. | Later equality follows from chain stabilization. `image-stabilization` |
| L13-E20 | Image/kernel sum, p. 7 | For x, choose y with f^a(x)=f^(2a)(y); decompose x=f^a(y)+(x−f^a(y)). | Second term killed by f^a; both inclusions in the sum checked. `image-kernel-sum` |
| L13-E21 | Kernel stabilization and “why?”, p. 7 | Keep source's ascending-chain prompt and choose positive threshold with K_b=K_(2b) for all later b. | Increasing inclusion follows by applying f once to f^r(x)=0; the needed recurrence is supplied under E23. `kernel-stabilization` |
| L13-E22 | Zero intersection, p. 7 | Write x=f^b(y), derive f^(2b)(y)=0, and use equal kernels to obtain x=0. | No injectivity of f assumed. `image-kernel-intersection` |
| L13-E23 | Missing persistence link, p. 8/Q01 | Prove image/preimage recurrences and propagation of a single equality. | f^−1 means set preimage; f need not be invertible. `stabilization-persistence` |
| L13-E24 | Exact Fitting statement, p. 8/Q01 | State exponent n=ℓ(M), also later exponents; handle n=0 using f^0=1_M. | On the zero module image and kernel are both zero. `fitting-statement` |
| L13-E25 | Missing bound, p. 8/Q01 | Among steps 0→1 through n→n+1, an equality must occur in each chain; persistence places all later equality at n. | n+1 strict inclusions violate E10. This does not confuse eventual stabilization with a numerical bound. `fitting-length-bound` |
| L13-E26 | Simultaneous-stabilization proof, p. 8/Q01 | Apply E20/E22 at n using I_n=I_(2n), K_n=K_(2n); retain eventual m≥max thresholds proof and extend to r≥n. | Both sum and zero intersection explicitly used. `fitting-stabilization` |
| L13-E27 | Meaning of final direct sum, p. 8 | Give addition isomorphism from external sum onto M, check kernel zero and both commuting inclusion paths. | u+v=0 implies u=−v in the zero intersection. `fitting-diagram` |

## Verification and references

All critical arguments were reconstructed from the source under the declared
conventions; no uninspected external reference is claimed. In particular,
proper length is proved before the strict-chain bound, the latter before
both equal-length/refinement and ACC+DCC, and persistence before the exact
Fitting bound. No circular dependence on length additivity or full
Jordan-Hölder uniqueness occurs.

Source exercises are preserved in the limited sense stated above. Essential
source prompts whose answers the taught theorem requires are explicitly
identified as proof completions. All mathematical decisions are autonomous
editorial decisions, not purported resolutions of handwriting by the user.

## Diagrams and visual decisions

Four editable TikZ diagrams, all with explicit `LTR`, `>=Stealth` and labeled
arrows, clarify the proofs:

1. `intersection-factors`: inclusion M_i∩N→M_i, the two quotient maps, and
   induced injection of quotient factors; both paths map x to x+M_(i−1).
2. `refinement-proof`: A→B and A→L→B, with identity endpoint maps. Arrows
   represent natural inclusions; L=q^−1(U) is strictly intermediate.
3. `simple-powers-hom`: S^m→T^n→T, with shortcut π_1 h; nonzero composition
   follows from surjectivity of h and nonzero π_1.
4. `fitting-diagram`: both natural embeddings into I_n⊕K_n, the addition
   isomorphism to M, and direct inclusions into M. Every path is typed and
   commutes; the zero-intersection argument proves injectivity.

Frames split the natural intersection
argument, refinement, separate image/kernel proofs, and the added exact-bound
argument at their mathematical transitions. Shared fonts/configuration are
unchanged. The final rendered self-check is recorded below.

### Source coverage: primary

| PDF page | Teaching frames (`lec13:` prefix) | Audit | Decisions |
| --- | --- | --- | --- |
| 1 | `series-refinement`, `composition-series`, `simple-sum-example`, `integer-examples` | Definitions, simple-sum series, Z9 example and Z exercise retained | E01-E04 |
| 2 | `length-definition`, `proper-submodule-length`, start of `intersection-factors` | Length, proper-submodule theorem, intersection chain, map and repetitions complete | E05-E07 |
| 3 | `intersection-factors`, `zero-image-induction`, start of `proper-length-proof-end` | Kernel/image, zero-or-simple factors, natural-map induction and source prompt accounted for | E07-E08 |
| 4 | `proper-length-proof-end`, `jordan-holder`, `composition-length-proof` | Strict inequality, source length/refinement theorem and strict-chain count complete | E08-E10 |
| 5 | `refinement-proof`, `simple-powers`, `transported-series`, `simple-powers-hom` | Insertion and termination, positive powers, transported factors, exponent equality and essential Schur contradiction complete | E11-E14 |
| 6 | `finite-length-chain-conditions`, `chain-conditions-converse`, `finite-length-subquotients`, `eventual-image-kernel` | Both directions, nonzero minimal factors, zero case, subquotients and endomorphism statements complete | E15-E18 |
| 7 | `image-stabilization`, `image-kernel-sum`, `kernel-stabilization`, `image-kernel-intersection` | Both chains, source kernel prompt and full element arguments complete | E19-E22 |
| 8 | `stabilization-persistence`, `fitting-statement`, `fitting-length-bound`, `fitting-stabilization`, `fitting-diagram` | Exact-length exponent proved with persistence/count; eventual proof retained and decomposition mapped | E23-E27; Q01 |

## Author self-check and handoff

- [x] All eight actual source images and every baseline item accounted for.
- [x] Hypotheses, definitions, essential proofs and boundary cases reconstructed.
- [x] Q01 resolved by a full explicit exponent-bound proof.
- [x] Diagram domains, arrows, labels and commuting paths checked algebraically.
- [x] Final isolated build and all 30 rendered pages self-checked.
- [x] Stable exact-fingerprint draft handed to the coordinator as separate reviewer.
- [x] Coordinator `/root` independently approved the unchanged draft on 2026-10-27; no finding returned.

### Final author verification and stable handoff (2026-10-27)

`make lecture LECTURE=13` passes with 30 PDF pages. Command output is
`build/author13-build.log`; diagnostics are in `build/lecture-13.log`.
There are no overfull boxes, missing characters, undefined controls or
remaining mathematical limitations. Shared unicode-math notices, underfull
cover boxes and the familiar endL/endR diagnostic pattern show no visible
counterpart in the inspected Persian text. No shared configuration changed.

Rendered using the bundled Python and
`scripts/review_pdf.py build/lecture-13.pdf --name author13 --dpi 125 --columns
2 --rows 2`. All 30 pages were read on eight contact sheets. All four diagram
frames (PDF pages 9, 14, 17 and 30) were also inspected individually. Final
wording changes (12-13 and 30) and the full exact-exponent argument (26-29)
were individually checked after the last build. Persian text, math, labels,
arrowheads and slide boundaries are legible, with no clipping or overlap.
Evidence: `build/visual/author13/manifest.json` and its numbered page images.
The manifest matches the final PDF fingerprint.

All 28 frames have source comments and unique labels; all 27 editorial IDs
occur in active source and this ledger. Four actual editable diagrams are
accounted for. Archived baseline comments reconstruct byte-for-byte to the
frozen original section. Active frames contain no pending-user qualification
or deferred proof step.

- Section SHA-256: `e2ae08870aa3f7c8f6742bfbf368453d95544c2d7cc2947bc0b8aaf51b515f3f`
- PDF SHA-256: `bb6a1b4696b90f3c1011c4e7bcc298fcf4cf3a0ff99b49c2bb5cf238b5395237`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Coordinator `/root`, who did not author this lecture, independently approved
these unchanged fingerprints on 2026-10-27 with no findings. See
`docs/reviews/13.md` for the source/proof reconstruction and all-page visual
evidence. Slides and PDF remain frozen; coordinator export is pending.
The author does not self-approve.
