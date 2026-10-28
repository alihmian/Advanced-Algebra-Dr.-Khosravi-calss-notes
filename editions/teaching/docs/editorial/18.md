# Lecture 18: Injective and Projective Modules, continued

- Status: `reviewed`
- Author: `/root/course_audit`.
- Separate final reviewer: `/root/reviewer`; report: `docs/reviews/18.md`.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section18.tex`.
- Preview: `build/lecture-18.pdf`, 28 content frames / 30 PDF pages.
- Reviewed export: `output/pdf/lecture-18-teaching.pdf` (coordinator after approval).

## Source audit and scope

All seven actual handwritten page images were read at
`build/source-pages/lecture-18/primary/page-1.png` through `page-7.png`.
Original: `sources/lectures/18 Injective and Projective Modules 2.pdf`,
variant `primary`, seven PDF pages. Its SHA-256 remains
`6190742200ffa23c61cb1e0d9bbdb9974f7caad5a68760d88d0d2a63529c0d65`.
The complete copied 23-frame baseline, frozen original ledger and full Q01–Q03
question source were read with `git show` at the recorded baseline commit.

Retained subjects: divisible abelian groups; injective/divisible equivalence;
two projective/free exercises; injectivity characterized by splitting;
the quotient construction proving its converse; products of injectives;
and the semisimple-ring/every-module-projective equivalence.
The p1 examples are Q divisible and Z not divisible. The old ledger's “Q/Z
examples” names those two groups, not an additional Q/Z example or theorem.
The source's p5 product is preserved as a product, not changed to a direct sum.
Its two essential proof directions are completed editorially. Both projective/
free exercises and the source's why-f-alone prompt remain unsolved exercises.

## Dependencies and conventions

- Associative unital rings and unital left modules; no general commutativity
  or nonzero-ring hypothesis. Groups carry their usual Z-module structure.
  The PID in the exercise is a commutative domain.
- `lec17:injective-definition`: extension across arbitrary monomorphisms;
  `lec17:baer-criterion`: extension from every left ideal;
  `lec17:projective-characterizations` and `lec17:projective-implies-split`:
  every short exact sequence ending in P splits. Its author has confirmed
  that these labels remain stable through the rewrite.
- `lec16:splitting-lemma`: section of the given quotient map iff retraction
  of the given monomorphism iff compatible isomorphism of exact sequences.
  Its active statement/constructions were inspected, including stable labels
  `split-right-map`, `split-right-inverse`, `split-left-inverse`, `split-left-map`.
- `lec06:semisimple-equivalences`: semisimple iff every submodule has a
  complement; `lec06:modules-over-semisimple-ring-general`: all modules over
  a semisimple ring are semisimple. Active statements/arguments inspected.
- Quotient modules, linear images/kernels, finite direct sums and product
  maps use earlier module definitions. A left ideal I suffices for R/I to be
  a left module; no multiplication of quotient rings is used.
- The product proof chooses a family of extensions within the course's
  choice/Zorn framework. There is no finite-support condition on a product.

Dependency order is acyclic. Lecture 17's Baer proof does not use divisibility.
The splitting converse constructs its own embedding and applies only the
assumed splitting property and 16. The final semisimple characterization uses
06 and 17, not an implication of the theorem still being proved.

## Frozen question dispositions

All three are mathematically resolved under teaching-edition authority. No
user answer or authority of the handwriting is inferred. The original question
project and historical PDF are untouched; no mathematical limitation remains.

| ID / source | Resolution and justification | Frames / decisions |
| --- | --- | --- |
| L18-Q01, p1 y∈D while group A is named | Normalize y∈A; A is used in x∈A, the theorem and both proofs; use the well-defined standard divisibility predicate | `divisible-definition`, `divisible-iff-injective`; E01–E02 |
| L18-Q02, p2 I=(n), zero case omitted | Extend f=0 from I=0 by the zero map. Otherwise choose n>0 before applying divisibility; Baer now covers every ideal | `divisible-injective-setup`, `divisible-injective-restriction`; E05–E06 |
| L18-Q03, p7 unspecified θ and θ⁻¹(R/I) | Take a section s of the actual p:R→R/I. Prove R=I⊕s(R/I), construct compatible θ and inverse η, check both identities, and write θ⁻¹(0⊕R/I). An arbitrary external isomorphism alone does not locate a complement of the given I | `projective-semisimple-splitting`, `projective-semisimple-complement`, `compatible-splitting-isomorphism`, `compatible-splitting-identities`; E25–E28 |

The old `lec18:projective-semisimple-complement-pending` survives as an alias
on the completed complement frame. No active deferred/provisional claim remains.
Editorial completions are justified mathematics, not claims of literal source text.

## Mathematical and pedagogical decisions

Every frame has its exact source-page comment and matching stable ID. Labels
below have prefix `lec18:`. All substantive proof additions are identified here.

| ID | Source / issue | Edited formulation / essential completion | Frame |
| --- | --- | --- | --- |
| L18-E01 | p1 definition/examples | Normalize group A; announce conventions/Z-module structure; verify Q, Z and zero examples | `divisible-definition` |
| L18-E02 | p1 theorem | State Z-module injectivity and recall the independently proved Baer criterion | `divisible-iff-injective` |
| L18-E03 | p1 f and g | Nonzero n gives unique representation kn; prove additivity/scalar compatibility and type the extension triangle | `injective-divisible-extension` |
| L18-E04 | p1 x=g(1) | Check y=f(n)=g(n)=ng(1) for every y,n≠0; preserve why-f prompt as exercise | `injective-divisible-element` |
| L18-E05 | p2 missing I=0 | Separate zero-map extension; choose positive generator only for nonzero I | `divisible-injective-setup` |
| L18-E06 | p2 restriction | Verify Z-linearity, g(kn)=f(kn), and conclude by Baer after both ideal cases | `divisible-injective-restriction` |
| L18-E07 | p2 two exercises | Preserve both; specify scalar rings/PID convention and empty basis for zero; no solutions added | `projective-free-exercises` |
| L18-E08 | p3 splitting theorem | Quantify over actual short exact sequences with their specified injection; recall compatible retraction criterion | `injective-splitting-theorem` |
| L18-E09 | p3 forward proof | Extend id_J along φ to ρ:B→J, check ρφ=id_J and invoke 16 | `injective-splitting-forward` |
| L18-E10 | p3 reverse problem | Arbitrary monomorphism g:A→B and map f:A→J, with typed desired θ | `splitting-injective-problem` |
| L18-E11 | p3 W asserted submodule | W is image of the linear map a↦(f(a),−g(a)); define quotient M and canonical q₀ | `pushout-quotient` |
| L18-E12 | p4 T/S | Express T=q₀i_J and S=q₀i_B; both are linear compositions; separate facts Sg=Tf and T monic | `pushout-maps` |
| L18-E13 | p4 square | Editable typed square without presupposing T is monic | `pushout-square` |
| L18-E14 | p4 commutativity | Full coset calculation; justify adding (f(a),−g(a))∈W | `pushout-commutativity` |
| L18-E15 | p4–5 monicity | T(j)=0 gives (j,0)=w(a); g monic gives a=0 and j=0, without requiring f monic | `pushout-monomorphism` |
| L18-E16 | p5 U | Check p:M→M/T(J) surjective with kernel T(J); apply splitting assumption and 16 to obtain UT=id_J | `pushout-retraction` |
| L18-E17 | p5 θ=US | Type composition, prove θg=USg=UTf=f, conclude for arbitrary extension problem | `pushout-extension` |
| L18-E18 | p5 product remark | Arbitrary product with unrestricted coordinates; empty product zero and zero injectivity handled | `product-injectives` |
| L18-E19 | p5 unproved product direction | Extend all π_αf, assemble θ into product, check linearity/θg=f coordinatewise | `product-extension-proof` |
| L18-E20 | p5 unproved factor direction | Zero-other-coordinate inclusion i_β and projection π_β satisfy π_βi_β=id; extend into product and project | `product-factor-proof` |
| L18-E21 | p6 three conditions | Specify unital left modules, regular-module meaning of semisimple ring and exact earlier criteria | `semisimple-equivalences` |
| L18-E22 | p6 complement prompt | Cite proved 06 criterion for f(A)=ker g; obtain B=f(A)⊕B′ and unique coordinates | `semisimple-projective-complement` |
| L18-E23 | p6 well-definedness prompt | Need both f(A)∩B′=0 and f monic, not monicity alone, for h(f(a)+b′)=a | `semisimple-projective-retraction` |
| L18-E24 | p6 h linearity omitted | Check addition/left scalar action using B′ a submodule; hf=id, then 16 and 17 imply projectivity | `semisimple-projective-linearity` |
| L18-E25 | p7 unspecified splitting | Use projectivity of actual R/I to obtain a section s of p(r)=r+I; I only needs to be a left ideal | `projective-semisimple-splitting` |
| L18-E26 | p7 complement of given I | r−sp(r)∈I and I∩s(R/I)=0 give actual internal equality, then 06 gives semisimplicity | `projective-semisimple-complement` |
| L18-E27 | p7 θ unspecified | Construct θ(r)=(r−sp(r),p(r)), η(i,z)=i+s(z); check domains and linearity | `compatible-splitting-isomorphism` |
| L18-E28 | p7 inverse/summand notation | Prove ηθ=id and θη=id, θ(I)=I⊕0, θ⁻¹(0⊕R/I)=s(R/I); check I=0,I=R and zero ring | `compatible-splitting-identities` |

No external textbook/web reference is claimed. Justifications are explicit
calculations in the deck and inspected earlier course results above.

## Editable diagrams and layout

Eight TikZ diagrams, in explicit LTR with `>=Stealth`, have typed arrows:

1. nZ→Z and nZ→A, extension g with gι=f (PDF 5).
2. I→Z and I→A, converse Baer extension (PDF 8).
3. J→B and id_J, giving ρφ=id_J (PDF 11).
4. Arbitrary g:A→B, f:A→J, desired dashed θ (PDF 12).
5. Square A→B, A→J, B→M, J→M, with Sg=Tf (PDF 15).
6. Exact 0→J→M→M/T(J)→0 with retraction U (PDF 18).
7. The square with T and U in opposite directions, UT=id_J (PDF 19).
8. Exact 0→I→R→R/I→0 with section s of the specified p (PDF 27).

Straight arrows make no unproved monicity assertion. Every commuting path and
section/retraction identity is checked in adjacent proof text. The final θ/η
construction uses evaluated inverse identities. Persian theorem statements
are prose outside mixed-script displays; calculations retain normal direction
and readable font. No small-font compression is used.

## Source coverage: primary

| Source PDF page | Teaching frames without lec18 prefix | Audit / decisions |
| --- | --- | --- |
| 1 | `divisible-definition`, `divisible-iff-injective`, `injective-divisible-extension`, `injective-divisible-element` | Definition, Q and Z examples, theorem, entire forward proof and source why-f exercise; E01–E04 |
| 2 | `divisible-injective-setup`, `divisible-injective-restriction`, `projective-free-exercises` | Full converse including zero case, restriction calculation/Baer, both source exercises; E05–E07 |
| 3 | `injective-splitting-theorem`, `injective-splitting-forward`, `splitting-injective-problem`, `pushout-quotient` | Entire statement/forward proof, reverse extension problem, W and M; E08–E11 |
| 4 | `pushout-maps`, `pushout-square`, `pushout-commutativity`, start of `pushout-monomorphism` | Both maps, square, coset calculation and monicity proof beginning; E12–E15 |
| 5 | end of `pushout-monomorphism`, `pushout-retraction`, `pushout-extension`, `product-injectives`, `product-extension-proof`, `product-factor-proof` | Complete monicity/splitting converse; product remark plus both essential proof directions; E15–E20 |
| 6 | `semisimple-equivalences`, `semisimple-projective-complement`, `semisimple-projective-retraction`, `semisimple-projective-linearity` | Three conditions, earlier equivalence cited, entire (2)⇒(3), necessary source why-prompts resolved; E21–E24 |
| 7 | `projective-semisimple-splitting`, `projective-semisimple-complement`, `compatible-splitting-isomorphism`, `compatible-splitting-identities` | Entire (3)⇒(1), actual internal complement, compatible θ/η, both inverse identities and precise inverse-image formula; E25–E28 |

No source item is omitted or reassigned. Earlier results are dependencies,
not silently presented as new proofs. The entire original slide draft remains
verbatim in comments after the active rewrite. All 23 baseline labels survive;
one completed frame additionally carries a clearer non-pending alias.

## Author self-check and handoff

- [x] All seven actual source pages and all copied items accounted for.
- [x] Full frozen ledger and Q01–Q03 read and resolved with reasons.
- [x] Hypotheses, sides, definitions and all essential arguments checked.
- [x] Eight diagrams typed and matched to the proved identities.
- [x] Final build and every rendered page visually inspected.
- [x] Stable exact-fingerprint handoff to separate final reviewer.
- [x] Independently approved by `/root/reviewer` with no corrections; approval recorded in `docs/reviews/18.md`.

### Final author verification (2026-10-28)

`make lecture LECTURE=18` passes with 30 PDF pages. Log:
`build/author18-build.log`; full TeX diagnostics: `build/lecture-18.log`.
No overfull boxes, missing characters or undefined controls are reported.
The shared unicode-math notices, underfull cover boxes and familiar endL/endR
diagnostic pattern have no visible counterpart in the inspected text.
No shared configuration has been edited.

Rendered with the bundled Python and
`scripts/review_pdf.py build/lecture-18.pdf --name author18 --dpi 125 --columns
2 --rows 2`. All 30 PDF pages were read on eight contact sheets. The changed
prose theorem statements (4 and 20), map statement (14), all eight diagram
pages (5, 8, 11, 12, 15, 18, 19, 27), both product proof directions (21–22)
and final compatible-complement construction (28–30) were additionally
inspected individually. All Persian text, equations, diagram nodes/arrows,
labels and page boundaries are readable without clipping or overlap.
Evidence is `build/visual/author18/manifest.json` and its numbered page images;
the manifest matches the exact final PDF fingerprint below.

The 28 active frames have 28 source comments, 28 editorial IDs and 29 unique
labels, including the retained pending-label alias. All 23 baseline labels
survive. The archived baseline reconstructs byte-for-byte to the frozen
original. The immutable original PDF was rehashed and matches the source
fingerprint above. There is no active deferred proof, provisional claim or
unsupported statement. The three preserved exercises remain exercises.

- Section SHA-256: `a9ad444ba5f7afd2a55a1d03239d49844731482315a553427229746500280c3c`
- PDF SHA-256: `ee44f5e15fc10df1f3a24d1507c98b0c1bea037cafe2d2e133205452c10f31a1`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

### Independent approval (2026-10-28)

The separate final reviewer `/root/reviewer` approved this exact-fingerprint
version with no correction. `docs/reviews/18.md` records all seven actual
source pages, the complete Q01–Q03 history, independently reconstructed
mathematics/counterexample checks, all eight diagrams and every PDF page
1–30 inspected individually at 125 dpi. The section/PDF/configuration
fingerprints above remain unchanged and bind that approval.

Slides remain frozen. Coordinator export of the reviewed PDF and records is
the next action. Author self-check remains distinct from final review.

