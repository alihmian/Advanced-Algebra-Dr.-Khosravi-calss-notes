# Lecture 09: Free modules

- Status: `reviewed`.
- Author: `/root/author04`.
- Authored: 2026-10-26; resumed and self-checked: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section9.tex`.
- Original source ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/09.md`.
- Independent final reviewer: `/root/reviewer`; report `docs/reviews/09.md`.
- Preview: `build/lecture-09.pdf` (18 PDF pages: cover, section divider, 16 content frames).
- Final reviewed export: `output/pdf/lecture-09-teaching.pdf` (pending separate approval).

## Sources and teaching scope

All four pages of `sources/lectures/09 Free modules .pdf`, variant `primary`,
were read as actual handwritten images. Immutable source SHA-256:
`1a018e52e45a024a2ad8f659341977be1b2f4556d05e33059b64ac01baaaf110`.
The frozen lecture ledger and complete two-question source were read; the
course reconnaissance priorities were also applied. The 15-frame baseline
is preserved as comments after the active edited material. No original
reference-edition source, question record, slide or output was changed.

All source subjects are retained: independence/dependence, basis/free module,
zero and regular examples, the cyclic nonfree integer quotient and its exercise,
nonfreeness of Q, the infinite-variable ideal and its exercise/hint, Noetherian
aside, quotient finite generation, extension finite generation with proof,
finite generation versus basis, nonfree quotient, nonfree Z6 submodule,
free-extension preview, and the nonfree polynomial ideal with the completed
nonprincipality argument. Two explicit source exercises (Z_n independence and
the infinite-variable ideal) remain exercises. The polynomial problem's own
source solution is completed rather than left with its missing key step.

The source free-extension result is announced as a preview with proof deferred
in the original to exact sequences. Here a minimal direct basis-lift proof is
provided as an editorial completion; it uses no later exact-sequence or
projectivity theorem. The Noetherian remark remains an explicitly defined
preview and is not used as a premise in this lecture.

## Dependencies, notation and boundary conventions

- All general results concern associative unital rings and unital **left**
  modules. Commutativity is local to Z, Z6, and polynomial examples.
- Basis means a **subset** `B⊆M`, with pairwise-distinct members in each finite
  relation and coefficients on the left in R. It is not a repeated indexed
  family. Uniqueness concerns a finite-support coefficient family, not ordering
  or inserting zero terms.
- Lecture 04 supplies generated submodules, finite-support external sums,
  kernel criterion and quotient maps: `lec04:unital-convention`,
  `lec04:generated-submodule`, `lec04:external-direct-sum`,
  `lec04:module-homomorphism`, `lec04:kernel-image`.
- `lec09:coordinate-map` supplies the direct construction
  `Phi_B:R^(B)→M`, and basis iff this map is bijective. This depends only on
  definitions and finite support, and is available for lecture 10. It does
  not assume any later invariant-basis-number theorem.
- Polynomial total degree over a field/domain and Bézout's identity in Z are
  elementary earlier algebra prerequisites. No UFD or projective-module
  theorem is needed for `(x,y)` or the free-extension proof.
- Free-extension proof: bases A of N and B of M/N, arbitrary representatives
  of B (choice is allowed in the course's Zorn/choice setting), then generation
  and independence of their disjoint union. For R≠0 the quotient basis members
  are nonzero, so the lifts are distinct and outside N. The zero ring is dealt
  with separately before that inference.
- Zero module has empty basis. Over the zero ring, `{1_R}={0}` is also a basis
  of its regular module, since the only coefficient is zero. The statement
  "an independent subset excludes zero" is explicitly conditional on R≠0.
  This subset-basis convention and zero-ring boundary were agreed with the
  coordinator authoring lecture 10; no universal zero exclusion is imposed.
- All three nonfree Z_n applications assume n≥2. For n=1 the quotient is
  zero, while n=0 quotient notation gives Z; both are free. The Z6 example is
  a **Z6-module**, not a Z-module.
- Finite-generation arguments allow empty finite generator lists and thus
  cover zero submodule/quotient. All infinite sums remain finite support.

## Baseline question dispositions

These are justified editorial resolutions, not user answers or claims about
precise intended wording. The original frozen question record is preserved.
No pending-user-confirmation notice remains in active teaching frames.

| Source issue | Editorial disposition | Justification | Affected frames |
| --- | --- | --- | --- |
| L09-Q01, p. 1 first definition: distinctness/coefficient domain omitted. | Resolved as L09-E01: quantify every finite list of pairwise-distinct `b_i∈B` and every `r_i∈R`. | Allowing repeated members would admit the spurious nontrivial relation `1b+(-1)b=0` over Z, contradicting the regular-module singleton example. The finite-support coordinate formulation gives the intended precise condition. | `linear-independence`, `basis-and-free-module`, `coordinate-map` |
| L09-Q02, p. 1 and p. 3 Z_n examples: range omitted. | Resolved as L09-E05/E10: impose n≥2 in each nonfree example; retain n=0,1 as stated free boundary cases. | Z_n is nonzero for n≥2 and every element is killed by the nonzero integer n, so no nonempty independent subset can be a basis. n=1 is zero with empty basis; Z/0Z is regular Z. This is independently checked, while its source exercise remains unsolved in the deck. | `zn-example`, `finite-generation-versus-basis` (alias `free-quotient`) |

## Mathematical and pedagogical decisions

Frame names below inherit the prefix `lec09:`. Every coherent active frame
group has exact source-page and stable editorial comments.

| Decision ID | Source location / problem | Edited formulation / essential argument | Verification | Frames |
| --- | --- | --- | --- | --- |
| L09-E01 | p. 1 independence lacks finite/distinct/coefficient precision. | Give the full definition, dependence witness, empty set and conditional zero exclusion. | Direct finite-relation definition; no coefficients silently taken outside R. | `linear-independence` |
| L09-E02 | p. 1 basis/free definitions. | Retain definitions and justify unique finite-support coefficients by subtracting two representations. | Pad finite supports by zeros; use independence. | `basis-and-free-module` |
| L09-E03 | p. 1 basis definition benefits from an explicit construction. | Add coordinate map from the external sum and its injection/evaluation triangle; identify generation with surjectivity and independence with zero kernel. | Every tuple has finite support; left linearity uses associativity and distributivity, with no commuting coefficients. | `coordinate-map` |
| L09-E04 | p. 1 zero and regular examples. | Prove empty basis and singleton `{1_R}`; explain zero-ring exception to zero exclusion. | `r1_R=r`; only scalar zero in the zero ring. | `basic-free-examples` |
| L09-E05 | p. 1 nonfree Z_n example with omitted range. | State n≥2 and explicit scalar ring; preserve the why/independence exercise; include free exceptions. | Torsion relation and nonzero module checked internally; Bézout verifies cyclic generators. | `zn-example` |
| L09-E06 | pp. 1-2 Q proof ignores empty/zero cases and nonzero coefficients. | Exclude empty basis and zero members; for two distinct nonzero rationals show both integer coefficients nonzero; for singleton cancel nonzero q in q/2=kq. | `bc(a/b)-da(c/d)=0`; `k=1/2∉Z`. | `rationals-not-free`, `rationals-singleton` |
| L09-E07 | p. 2 infinite-variable ideal exercise/hint. | Preserve exercise, clarify properness via constant term, and sharpen its finite-variable specialization hint without inserting a solution. | Author internal verification: finite proposed generators involve finitely many variables and have zero constant term; setting those variables to zero kills all generators but not a fresh x_j. | `non-finitely-generated-submodule` |
| L09-E08 | p. 2 Noetherian aside uses a future term. | Define left-Noetherian as preview; announce later submodule result and explicitly avoid using it here; prove quotient finite generation directly. | Commutative preview checked by reference R1; general left version verified internally by induction on submodules of R^n and a finite free cover. | `finite-generation-remarks` |
| L09-E09 | pp. 2-3 extension finite generation. | Preserve no-extra-hypothesis statement; supply generator choice, lift diagram and full subtract/correct argument. | `q g-tilde=g`; quotient generation reduces remainder to N. No Noetherian hypothesis. | `finite-generation-extension`, `finite-generation-extension-proof` |
| L09-E10 | p. 3 finite generation/basis and quotient remarks. | Correct range n≥2 throughout; retain independence exercise and illustrate quotient failure over Z. | Earlier verified Z_n nonfreeness; no implication that every generating set contains a basis. | `finite-generation-versus-basis` (alias `free-quotient`) |
| L09-E11 | p. 3 nonfree submodule example. | Keep scalar ring Z6 and show common nonzero annihilator 3 kills every element, ruling out all possible nonempty bases, not merely the displayed generator. | N nonzero and 3≠0 mod 6; empty set cannot generate N. | `nonfree-submodule-z6` |
| L09-E12 | p. 4 free-extension preview with proof postponed. | Supply minimal direct proof from bases/lifts, generation and projected independence; separate zero ring; justify distinct/disjoint lifts. | Applying q to a finite relation kills the N terms and forces all lift coefficients zero, then A independence finishes. No later theorem. | `free-extension-preview` |
| L09-E13 | p. 4 `(x,y)` asserted nonprincipal without proof. | Prove N nonzero/proper; if x=fa,y=fb, total degree forces f constant or linear. Constant gives a unit; linear forces x,y proportional, contradicted at (0,1). | Total degree is additive for nonzero polynomials over the real field. | `polynomial-ideal` |
| L09-E14 | p. 4 nonfree ideal proof needs all candidate-basis cases. | Exclude empty/singleton bases; choose distinct nonzero f,g and give relation with nonzero coefficients g,-f. | Commutativity gives gf-fg=0. No invalid inference from one bad generating pair. | `polynomial-ideal-proof` |

## Inspected verification reference

**R1.** The Stacks Project, [Section 10.31, tag 00FM](https://stacks.math.columbia.edu/tag/00FM), opening definition of a Noetherian ring and Lemma 10.31.4(2), inspected 2026-10-26. This verifies the **commutative** Noetherian aside. Its extra finite-presentation and algebraic-geometry material is not added. For the noncommutative left version, the internal verification is: induction on n gives every submodule of `_R R^n` finitely generated by its last-coordinate ideal and the kernel in R^(n-1); take the preimage under a finite generating map R^n→M. This uses the independent finite-generation extension argument established in this lecture, not a future theorem as an assumption.

No other external material is claimed as inspected/used for this lecture.
All remaining mathematical statements have direct elementary verifications
recorded above and, for taught proofs, in the slides.

## Editable proof diagrams and design

1. `coordinate-map`: triangle with regular left R, finite-support external
   sum R^(B), and M. The injection epsilon_b puts r in the b-coordinate;
   `Phi_B epsilon_b(r)=rb`. This explains how scalar coordinates become
   elements, without falsely assuming Phi_B surjective for arbitrary B.
2. `finite-generation-extension-proof`: `g-tilde:R^t→M`, quotient `q:M→M/N`,
   and surjection `g:R^t→M/N`. The triangle commutes because both
   routes send `(r_i)` to `Σr_i(m_i+N)`. The first map is not marked surjective;
   the remaining N correction is part of the proof, not hidden in the diagram.

Both diagrams are editable TikZ in LTR contexts. Proofs are split by their
mathematical purpose, including the two independent failures for Q. No tiny
text or automatic shrink is used. Shared Wildcat fonts, Persian prose,
centered normal-direction equations and proof alignment are retained.

### Source coverage: primary

| PDF page | Teaching frames | Source/mathematical audit | Decisions |
| --- | --- | --- | --- |
| 1 | `linear-independence`, `basis-and-free-module`, `coordinate-map`, `basic-free-examples`, `zn-example`, `rationals-not-free` | Entire page definitions, zero/regular/cyclic examples and start of Q argument retained; both baseline questions repaired. | E01-E06 |
| 2 | `rationals-not-free`, `rationals-singleton`, `non-finitely-generated-submodule`, `finite-generation-remarks`, `finite-generation-extension`, `finite-generation-extension-proof` | Q cases complete; infinite-variable exercise/hint, Noetherian aside, quotient remark and extension theorem/proof retained. | E06-E09 |
| 3 | `finite-generation-extension-proof`, `finite-generation-versus-basis` (alias `free-quotient`), `nonfree-submodule-z6` | Proof continuation, finite-generation/basis exercise, nonfree quotient and correctly typed Z6 submodule retained. | E09-E11 |
| 4 | `free-extension-preview`, `polynomial-ideal`, `polynomial-ideal-proof` | Source preview retained with an independent elementary completion; polynomial ideal's nonprincipality and dependence proof fully justified. | E12-E14 |

## Author self-check and handoff

- [x] All four handwritten pages and both frozen source questions read/accounted for.
- [x] General left-module conventions, finite relations and coefficient domains explicit.
- [x] Zero/empty/singleton/range boundaries checked; basis convention coordinated with lecture 10.
- [x] All essential taught proofs completed; original exercises preserved as exercises.
- [x] Two editable proof diagrams checked against their actual maps and identities.
- [x] Final isolated build and all rendered frames visually inspected.
- [x] Exact source/PDF/configuration fingerprints handed to independent reviewer; author edits paused.
- [x] Independent final approval recorded; no correction was required.

No mathematical limitation remains identified. Independent final review approved
the exact stable draft on 2026-10-27 without a correction. Slides remain frozen;
the coordinator handles final export.

### Final build, visual self-check and stable handoff (2026-10-27)

- `make lecture LECTURE=09` passes with 18 PDF pages. Build log `build/lecture-09.log`; command transcript `build/author09-build.txt`. No overfull, missing-character or undefined-control warning occurs. Shared template bidi/font diagnostics were checked against actual rendering.
- All 18 pages inspected in three numbered sheets at 110 dpi. Individual full-size inspection additionally covered pages 3, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17 and 18, including both diagrams, the zero/range cases, all repaired proofs and the source previews. The latest wording/spacing on edited pages was rechecked after the final build. No clipping, overlap, illegible equation, broken Persian direction or unreadable arrow label found.
- Render evidence: `build/visual/lecture09/manifest.json`, `page-01.png` through `page-18.png`, and `sheet-01.png` through `sheet-03.png`.
- All 16 active frames have exact source comments and matching editorial IDs; 17 unique `lec09:` labels include the retained `free-quotient` alias.
- Section SHA-256: `64b104fd9e304780e8e0636f831e77e2966a99b793bd8cfd9c3542f335587ab6`.
- PDF SHA-256: `e200987a97c7580707223d7e6a9fddee5159e885940ca14b67984c39d1e4c8fe`.
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`.

These fingerprints bind the stable draft sent to the separate reviewer.
Author self-check does not authorize export; the review report must approve
these exact files. No original reference-edition file was changed.

### Independent final approval (2026-10-27)

`/root/reviewer` approved the exact three fingerprints above in
`docs/reviews/09.md`, after independently inspecting all four handwritten pages,
both questions, critical proofs, both diagrams and all 18 rendered pages. No
mathematical or visual correction was requested. This update changes only the
editorial status and checklist; approved slides/PDF remain unchanged.
