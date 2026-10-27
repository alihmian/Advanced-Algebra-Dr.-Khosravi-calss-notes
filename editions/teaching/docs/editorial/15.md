# Lecture 15: Jacobson Radical

- Status: `reviewed`
- Author: `/root/course_audit`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section15.tex`.
- Frozen original ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/15.md`.
- Independent final reviewer: coordinator `/root`, who did not author this lecture; report `docs/reviews/15.md`.
- Preview: `build/lecture-15.pdf`, 42 pages: cover, divider, 40 content frames.
- Reviewed export: `output/pdf/lecture-15-teaching.pdf`, pending independent approval and coordinator export.

## Sources, comparison and scope

All 29 actual page images were individually viewed at 150 dpi, not inferred
from the typed draft. Immutable sources:

| Variant | Exact original path | Pages | SHA-256 |
| --- | --- | --- | --- |
| A / `unresolved-a` | `sources/lectures/15 Jacobson Radical.pdf` | 16 | `a0a2b9ef216a8e8332c2186abc7b6d47ea3216e21c9cd6d7d79eb6df51d6504b` |
| B / `unresolved-b` | `sources/lectures/15 Jacobson Radical_241111_015647.pdf` | 13 | `bc5501c6c90cff1afae1b5376aeb2010b270a9f9f62f70e419c5a2f9bad61646` |

Images are at `build/source-pages/lecture-15/unresolved-a/` and
`unresolved-b/`. The entire frozen ledger and all three frozen question
records, including the complete question TeX, were read. The whole copied
slide draft is archived verbatim as comments after the active rewrite.
Original PDFs, root transcription files and historical question projects
remain untouched.

**Comparison:** B1-12 match the mathematics of A1-12 page for page. A2 adds
the red warning that a quotient by a left ideal is a module and need not be a
ring. A10 adds nil/nilpotent emphasis; A11 adds a radical-notation annotation.
No B-only theorem or conflicting replacement was found. B13 contains only the
Hopkins-Levitzki statement at the beginning of A13. The proof in the rest of
A13 and all of A14-16 are additional material, retained in full with A-only
provenance. Repeated B material is represented once by the corresponding
frames and explicit parallel-source comments, rather than duplicated.

The editorial order follows all of A, with B cross-accounted below. This is a
justified coverage choice under the teaching-edition policy, not a claim that
a user selected a historically authoritative version. No subject is omitted:
radical definitions/examples, ideal action, primitive intersections,
annihilator characterization, finite intersections, semisimplicity, products,
quotients, finite maximal ideals, inverse/unit criteria, equality of sides,
nil versus nilpotent, nil one-sided ideals, Artinian radical nilpotence,
Hopkins-Levitzki, ring/module corollaries, the nonunital counterexample and the
final nilpotent-ideal consequence all remain.

## Dependencies and conventions

- Main development: associative unital rings and unital left modules, with no
  commutativity except the explicitly commutative results/examples. Right
  ideals/modules and opposite multiplication are identified explicitly.
- `lec05:maximal-existence`, `lec05:maximal-quotient-simple`,
  `lec05:submodule-correspondence`: existence over proper submodules, simple
  quotients and their inverse/order-preserving correspondence. The latter
  was independently approved after L05-R01; it is not falsely attributed to 04.
- `lec04:first-isomorphism`, cyclic structure and quotient constructions:
  evaluation r↦rx, diagonal embedding, cyclic quotients, lifted factor maps.
- `lec14:primitive-ideal-characterization`,
  `lec14:primitive-ideal-annihilator`, annihilator and simple-ring conventions:
  a primitive ideal is the annihilator of a nonzero simple unital left module.
  Local calculations establish each additional inclusion needed here.
- `lec12:opposite-ring`, `lec12:artin-wedderburn`: the opposite multiplication
  is x⋆y=yx; units in R and R^op coincide. Matrix division-ring order is checked
  by B_ij=y_i x_j^−1, not commuted coefficients.
- `lec06:semisimple-equivalences`,
  `lec06:modules-over-semisimple-ring-general`: submodules of semisimple modules
  are semisimple, and every module over a semisimple ring is semisimple.
- `lec11:artinian-criteria`, `lec11:semisimple-criterion`, inheritance and finite
  sums: minimal finite intersection; both chain conditions on semisimple
  factors; Artinian cyclic/finite-sum arguments.
- Lecture 13 composition series, finite length iff both chain conditions and
  source-compatible refinement: finite simple sums have composition series;
  finitely many lifted factor series concatenate after repetitions are removed.
- The source's third-isomorphism step is proved directly by a typed quotient
  map here; no missing general theorem is assumed.
- Dependency order is strictly forward: primitive intersections -> radical
  annihilators/two-sidedness -> matrix radical zero and product classification
  -> semisimple criterion/quotient -> inverse/unit criteria -> equality of
  sides -> nil ideals -> Artinian radical nilpotence -> Hopkins-Levitzki.
  Neither Nakayama nor Hopkins-Levitzki is used in the radical nilpotence proof.
- Boundary cases: ambient empty intersection and zero ring, zero factor in a
  product, empty decomposition, m=0 finite intersection, nonzero division rings
  and n≥1 matrices, nonzero simple Artinian rings, zero module/filtration factors,
  zero representatives in the nil example, and zero-generator modules.
- The zero-product Prüfer ring is an explicitly labeled **nonunital** exception
  used only for its ideal-chain counterexample. Its ideals are exactly additive
  subgroups; the unital radical/unit theorems are not applied to it.

Stable dependencies reserved directly for lecture 16:
`lec15:radical-definitions`, `lec15:radical-annihilators`,
`lec15:radical-consequences`, `lec15:unit-criterion`, and
`lec15:left-right-equality`. The complete two-sided inverse argument is
`lec15:unit-criterion-proof`. These precede and are independent of Nakayama
and Hopkins-Levitzki. All 32 baseline frame labels are retained; added lemmas
have separate unique labels.

## Baseline question dispositions

These are autonomous editorial decisions, not invented historical answers.
No live clarification or user-answer gate applies to this edition.
Frame names in this record inherit the prefix `lec15:`.

| Issue | Editorial disposition | Justification | Frames |
| --- | --- | --- | --- |
| L15-Q01, both entire variants / especially A13-16 versus B13 | Retain all A material and use its order; account for matching B1-12 once, B13 statement once. Keep the authority distinction in this record and archive. | Full visual comparison found no B-only theorem or conflicting replacement. Omitting A's continuation would omit the central proof and consequences. The teaching policy authorizes the documented coverage choice without asserting source authority. | All frames and both coverage tables |
| L15-Q02, A14 middle/nested quotient | Use B=J^(k+1)M throughout: zero is B/B and both nested quotients have denominator B. Prove the induced factor isomorphism explicitly. | The original J^kM/J^(k+1)M need not be zero; a common base is required. The map u+U_t↦(u+B)+(U_t/B) is linear, bijective and well-defined because B⊆U_t. | `lift-composition-series`, `lift-factor-isomorphism`, `filtration-concatenation` |
| L15-Q03, A1/B1 repeated matrix subscript; A4/B4 repeated exercise | State the exercise for both radicals without claiming a literal subscript correction. Prove the needed left result before use; the proved general equality supplies the right result. | The column module D^n is simple and faithful, so the annihilator characterization forces J_l(M_n(D))=0. Later J_l=J_r gives both sides. | `radical-examples`, `matrix-radical-zero`, `left-right-equality` |

## Mathematical and pedagogical decisions

| ID | Source / issue | Edited formulation and essential completion | Frames |
| --- | --- | --- | --- |
| L15-E01 | A1/B1 says arbitrary ring; unitality needed later | Announce the unital main development, right/left maximal families, empty intersection and zero ring. Nonzero R has maximal left ideals and hence proper radical. Reserve the source nonunital exception. | `radical-definitions` |
| L15-E02 | A1/B1 examples and exercise | Retain Z/division examples with nonzero division ring; normalize matrix exercise to both sides and n≥1. | `radical-examples` |
| L15-E03 | A2/B2 IM; extra A2 caution | Include empty sum and prove additive/left-scalar closure. Distinguish quotient module by a left ideal from quotient ring by a two-sided ideal. | `ideal-times-module` |
| L15-E04 | A2/B2 primitive intersection and “why?” | For nonzero x in simple S, r↦rx is onto with kernel Ann(x). Invoke simple quotient iff maximal; give commuting cyclic-quotient triangle. Intersection over nonzero x equals Ann(S). | `primitive-intersection` |
| L15-E05 | A2/B2 second lemma | Use S=R/L simple and apply its annihilator to 1+L, proving Ann(S)⊆L. | `maximal-contains-primitive` |
| L15-E06 | A3/B3 both radical inclusions | Write both elementwise containments, use primitive-annihilator characterization and handle empty families at zero. | `radical-annihilators` |
| L15-E07 | A4/B4 consequences | Prove two-sided annihilator closure, infer two-sided radical and annihilation of simples. Prove the commutative element/module annihilator equality using S=Rx. | `radical-consequences` |
| L15-E08 | A1/A4 and B1/B4 matrix exercise needed on p. 5 | Complete the essential prerequisite: column action is simple by the explicitly ordered matrix B_ij=y_i x_j^−1; action is faithful by standard columns. Ann=0 forces radical zero. | `matrix-radical-zero` |
| L15-E09 | A4-5/B4-5 finite intersection | Use all finite intersections including R, choose minimal by DCC, and intersect with an arbitrary additional maximal ideal. This handles zero without claiming every unital ring is nonzero. | `finite-intersection` |
| L15-E10 | A5/B5 semisimple forward criterion | State equivalence including zero, use finite simple regular decomposition for Artinian, and Wedderburn plus proved matrix/product prerequisites for radical zero. | `semisimple-criterion` |
| L15-E11 | A5/B5 product-maximal classification asserted | Multiply by central idempotents (1,0),(0,1) to split every left ideal; maximality forces one factor full and the other maximal. | `product-maximal-ideals` |
| L15-E12 | A5/B5 product radical | Intersect the classified maximal ideals, extend by finite induction, justify transport under ring isomorphism, and finish the source's Wedderburn argument. Empty/zero factors checked. | `product-radical` |
| L15-E13 | A6/B6 converse | Give typed linear diagonal map into the finite simple-quotient sum, kernel intersection, image isomorphism and semisimple-submodule conclusion. | `semisimple-converse` |
| L15-E14 | A6/B6 simple Artinian product conclusion | State nonzero unital simple hypothesis; J proper/two-sided implies zero; simplicity excludes two nonzero Wedderburn factors, giving a single matrix ring. | `simple-artinian-matrix` |
| L15-E15 | A7/B7 quotient radical | Explain left-ideal correspondence and common action, reflect intersections by preimages, then apply Artinian quotient inheritance and the criterion. | `radical-quotient` |
| L15-E16 | A7/B7 finitely many maximals | Use weak descending product chain, stabilize, and prove the finite product-in-prime inference by choosing an element outside the prime from each factor. | `finitely-many-maximals` |
| L15-E17 | A8/B8 inverse criterion | Make the missing principal-left-ideal properness explicit: no left inverse means R(1−ra)≠R; put it in a maximal left ideal and get 1∈L. | `left-inverse-criterion` |
| L15-E18 | A8/B8 remaining equivalences | Use nonzero as in the simple module to get s=ras; left inverse kills s. Third-to-first uses proved annihilator equality; right analogue stated with correct order. | `left-inverse-proof` |
| L15-E19 | A9/B9 unit criterion setup | State all r1,r2; construct tx=1 with x=1−r1ar2 and t=1+tr1ar2. Reverse implication uses r2=1. | `unit-criterion` |
| L15-E20 | A9/B9 compressed two-sidedness | Since c=tr1ar2∈J_l, t=1+c has a left inverse u. Explicitly calculate u=u(tx)=(ut)x=x, hence xt=ut=1. | `unit-criterion-proof` |
| L15-E21 | A9-10/B9-10 equality | Apply the unit criterion to R^op; 1−r1⋆a⋆r2=1−r2ar1 and units agree. Renaming the arbitrary r1,r2 yields J_l=J_r and common notation. | `left-right-equality` |
| L15-E22 | A10/B10 nil definitions | Separate element-dependent nil powers from one uniform ideal power; define finite products/sums and the empty sum. | `nil-definitions` |
| L15-E23 | A10-11/B10-11 example setup | Retain Z-polynomial quotient and generator exponents; name its ideal a to avoid confusing it with the radical J(R). Explain finite-variable, zero-constant representatives. | `nil-not-nilpotent` |
| L15-E24 | A10-11/B10-11 unproved nilness | For variables x1..xm use N=1+Σ_i i; every monomial of f^N has a generator x_i^(i+1) as divisor, hence f^N∈I. Handle f=0 separately. | `nil-example-bound` |
| L15-E25 | A11/B11 nonnilpotence assertion | Exhibit x_n^n+I in a^n. It is not divisible by any monomial generator of I, and monomial independence prevents cancellation from producing it. | `nil-example-nonzero-powers` |
| L15-E26 | A11/B11 nil one-sided ideal theorem | Give geometric-sum left inverse for 1−ra and right inverse for 1−ar; use correctly sided closure and criteria. | `nil-contained-radical` |
| L15-E27 | A11-12/B11-12 radical nilpotence | Stabilize powers J^k, define Σ of left ideals L with J^kL≠0, show J∈Σ and choose a member minimal in this family. No Nakayama/Hopkins dependency. | `artinian-radical-nilpotent` |
| L15-E28 | A12/B12 minimal-member mechanism | Explain choice of a with J^ka≠0, prove Ja left-ideal closure and inclusion in L0, compute J^k(Ja)≠0, and conclude Ja=L0 by relative minimality. | `radical-minimal-ideal` |
| L15-E29 | A12/B12 contradiction and corollary | From a=ta, use unit 1−t to get a=0. For nil one-sided I⊆J, I^k⊆J^k=0; retain source prompt to verify this product inclusion. | `radical-nilpotent-conclusion` |
| L15-E30 | A13/B13 statement | State all modules unital left, J nilpotent and R/J semisimple, with equivalence ACC/DCC/finite length. Include M=0 and recall 13's established implication. | `hopkins-levitzki` |
| L15-E31 | A13 proof, absent from B | Define Nk and quotient action; check changing both r mod J and x mod J^(k+1)M, and inherit axioms/unitality. State two-sided requirement for general factor action. | `radical-filtration` |
| L15-E32 | A13-14 proof, absent from B | Prove same R/RJ submodules and hence same chain conditions/simplicity. Treat BOTH Noetherian and Artinian M via inherited condition on semisimple Nk and the 11 criterion. | `filtration-factors` |
| L15-E33 | A14 Q02, absent from B | Use common B=J^(k+1)M, zero B/B, and take preimages of the composition series. Zero factors give no new step. | `lift-composition-series` |
| L15-E34 | A14 nested quotient error | Give the explicit linear bijection U_(t+1)/U_t→(U_(t+1)/B)/(U_t/B), checking representative equality, surjectivity and types; draw commuting quotient square. | `lift-factor-isomorphism` |
| L15-E35 | A14 omitted concatenation detail | Insert each finite series in ascending radical filtration order, remove repeated boundaries and zero blocks, and count finitely many finite pieces. Applies to both chain hypotheses. | `filtration-concatenation` |
| L15-E36 | A14-15 ring theorem | Apply the proved H-L theorem to the Artinian regular module, after earlier radical nilpotence and semisimple quotient; preserve the source Hopkins/1939 identification. | `artinian-implies-noetherian` |
| L15-E37 | A15 finitely generated and commutative consequences | Use prior cyclic quotient theorem and finite-sum inheritance, retain the cyclic-map/kernel exercise, then H-L gives all three properties. Include zero generator list. | `fg-modules-artinian` |
| L15-E38 | A15-16 nonunital exception | State prime p explicitly, define P with zero multiplication, prove absence of identity and identify its ideals with additive subgroups. | `nonunital-counterexample` |
| L15-E39 | A16 chain claims need verification | Unbounded subgroup orders give all P_n and hence P; bounded orders put it in finite P_N. Thus proper subgroups are finite and DCC holds, while P1<P2<... violates ACC. | `nonunital-chain-proof` |
| L15-E40 | A16 final remark | Radical is two-sided nilpotent, so the hypothesis forces J=0 and the established criterion gives semisimplicity. Include zero ring. | `no-nilpotent-ideals` |

## Proof verification and references

All essential proofs above were reconstructed from the actual source pages and
prior established lecture results. No uninspected external reference is cited.
The author checked factor order over a division ring, all image/kernel and
quotient map domains, both inverse identities in the unit proof, the monomial
ideal argument, the family-relative minimality proof and the finite
concatenation without an assumed length-additivity theorem.

Source exercises remain visible. The matrix-left-radical calculation is solved
because the source subsequently uses it as a proof prerequisite; the right
calculation follows only after the general equality is proved. The annihilator
maximality prompt is completed using the established simple-quotient criterion.
The nil-power inclusion and cyclic-map/kernel prompts remain exercises whose
underlying elementary mechanisms are already established. No unrelated
classification or new syllabus topic was imported.

## Editable diagrams and presentation

Three editable TikZ diagrams use explicit `LTR`, `>=Stealth`, readable labels:

1. `primitive-intersection`: R→S via r↦rx, quotient q:R→R/Ann(x), and the
   induced isomorphism R/Ann(x)→S. Both paths evaluate r to rx.
2. `semisimple-converse`: R→D=⊕R/L_i, projection π_i:D→R/L_i and q_i:R→R/L_i.
   The equation π_i φ=q_i and kernel intersection explain the embedding.
3. `lift-factor-isomorphism`: U_(t+1)→U_(t+1)/B, both quotient maps and θ between
   the quotient factors. Both paths send u to (u+B)+(U_t/B); every base is B.

Source-dense arguments were split into separate prerequisite/proof frames:
product classification, two-sided inverse, nil example, both H-L directions,
quotient lifting and nonunital chain verification. No shared font/theme or
configuration was edited. Final build/render evidence is recorded below.

### Source coverage: A / unresolved-a

| PDF page | Frames (`lec15:` prefix) | Audit | Decisions |
| --- | --- | --- | --- |
| 1 | `radical-definitions`, `radical-examples`; matrix prompt completed in `matrix-radical-zero` | Both radicals, examples and matrix question accounted for | E01-E02, E08; Q01/Q03 |
| 2 | `ideal-times-module`, `primitive-intersection`, `maximal-contains-primitive` | IM closure, A's extra red module/ring caution, both primitive/maximal lemmas complete | E03-E05 |
| 3 | `radical-annihilators` | Both containments and simple-module intersection complete | E06 |
| 4 | `radical-consequences`, `matrix-radical-zero`, start of `finite-intersection` | Commutative consequence, two-sidedness, simple annihilation, repeated matrix prompt and minimal-family setup complete | E07-E09; Q03 |
| 5 | `finite-intersection`, `semisimple-criterion`, `product-maximal-ideals`, `product-radical` | Finite-intersection end and full source forward proof, including needed prerequisites, complete | E09-E12 |
| 6 | `semisimple-converse`, `simple-artinian-matrix` | Diagonal embedding and simple Artinian result complete; single factor justified | E13-E14 |
| 7 | `radical-quotient`, `finitely-many-maximals` | Quotient correspondence and finite-maximal product/prime proof complete | E15-E16 |
| 8 | `left-inverse-criterion`, `left-inverse-proof` | All three equivalences and correctly ordered right analogue accounted for | E17-E18 |
| 9 | `unit-criterion`, `unit-criterion-proof`, start of `left-right-equality` | Full two-sided inverse step and equality proof setup complete | E19-E21 |
| 10 | `left-right-equality`, `nil-definitions`, `nil-not-nilpotent`, `nil-example-bound` | Equality continuation, definitions/emphasis, polynomial example and nil bound accounted for | E21-E24 |
| 11 | `nil-not-nilpotent`, `nil-example-bound`, `nil-example-nonzero-powers`, `nil-contained-radical`, start of `artinian-radical-nilpotent` | Example completed in both directions; one-sided theorem and stabilization proof setup complete | E23-E27 |
| 12 | `artinian-radical-nilpotent`, `radical-minimal-ideal`, `radical-nilpotent-conclusion` | Σ, relative minimality, contradiction and nil-ideal consequence complete | E27-E29 |
| 13 | `hopkins-levitzki`, `radical-filtration`, start of `filtration-factors` | Statement, quotient action and same-submodule mechanism complete; proof is A-only | E30-E32 |
| 14 | `filtration-factors`, `lift-composition-series`, `lift-factor-isomorphism`, `filtration-concatenation`, start of `artinian-implies-noetherian` | Both chain hypotheses, corrected exponents, factor isomorphism and concatenation fully proved | E32-E36; Q02 |
| 15 | `artinian-implies-noetherian`, `fg-modules-artinian`, start of `nonunital-counterexample` | Hopkins, module/commutative corollaries and exception setup complete | E36-E38 |
| 16 | `nonunital-counterexample`, `nonunital-chain-proof`, `no-nilpotent-ideals` | Zero-product example verified and final consequence proved; remaining area blank | E38-E40 |

### Source coverage: B / unresolved-b

| PDF page | Correspondence / represented frames | Audit / differences |
| --- | --- | --- |
| 1 | A1: definitions/examples; completed matrix prerequisite | Same mathematical content and repeated-subscript issue; E01-E02/E08 |
| 2 | A2: IM, primitive intersection, maximal contains primitive | Same mathematics; A's extra quotient-ring warning retained with A provenance; E03-E05 |
| 3 | A3: radical annihilators | Repeated material represented once; E06 |
| 4 | A4: consequences, matrix prompt, finite-intersection setup | Same content; E07-E09 |
| 5 | A5: finite intersection, semisimple forward, product formula | Same source proof; prerequisites completed editorially; E09-E12 |
| 6 | A6: diagonal embedding and simple Artinian theorem | Same content; E13-E14 |
| 7 | A7: quotient and finitely many maximals | Same content; E15-E16 |
| 8 | A8: inverse criterion and both remaining implications | Same content; E17-E18 |
| 9 | A9: unit criterion and left/right equality setup | Same content; E19-E21 |
| 10 | A10: equality end, nil definitions/example | Same mathematics; additional A emphasis is not conflicting content; E21-E24 |
| 11 | A11: example, nil one-sided ideals and radical stabilization | Same mathematics; A notation annotation only; E23-E27 |
| 12 | A12: minimal-ideal nilpotence proof and corollary | Same content; E27-E29 |
| 13 | A13 **statement only**: `hopkins-levitzki` | B ends after the statement. E31-E40 have A-only provenance; no missing B continuation is inferred. |

## Author self-check and handoff

- [x] All 29 actual source pages and all copied source items accounted for.
- [x] Full frozen Q01-Q03 read and resolved editorially with reasons.
- [x] Hypotheses, sides, definitions, all essential proofs and boundary cases checked.
- [x] All three diagram maps, quotient bases, labels and path identities checked.
- [x] Final isolated build and all 42 rendered pages visually self-checked.
- [x] Stable exact-fingerprint draft handed to coordinator `/root` for separate review.
- [x] Independent review correction implemented and independently rechecked; approved by `/root`.

### Final author verification and stable handoff (2026-10-27)

`make lecture LECTURE=15` passes with 42 PDF pages. Command output:
`build/author15-build.log`; TeX diagnostics: `build/lecture-15.log`.
No overfull boxes, missing characters or undefined controls are reported.
Shared unicode-math notices, underfull cover boxes and the familiar endL/endR
diagnostic pattern have no visible counterpart in the inspected text.
No shared configuration changed.

Rendered using the bundled Python and
`scripts/review_pdf.py build/lecture-15.pdf --name author15 --dpi 125 --columns
2 --rows 2`. All 42 pages were read on eleven contact sheets. All three diagram
frames (PDF pages 6, 15 and 36) were also inspected individually. Matrix proof
(10), final unit wording/calculation (21-22), nil example (26-27), relative
minimality (30), full filtration/concatenation (33-37), final Hopkins wording
(38) and the nonunital exception/proof (40-41) were checked individually.
All equations, arrows, Persian prose, mixed-script labels and boundaries are
legible, with no clipping or overlap. Evidence:
`build/visual/author15/manifest.json` and its numbered page images. The manifest
matches the final PDF fingerprint.

Forty active frames have forty source comments and forty unique labels; all
32 baseline labels are retained and all forty editorial IDs occur in source
and ledger. The archived draft reconstructs byte-for-byte to the frozen
baseline. Both original PDFs were rehashed and still match the immutable
manifest values above. Active content has no deferred proof or provisional
mathematical claim. Historical source authority is distinguished from the
justified editorial coverage choice in this record.

- Section SHA-256: `718c0c38890f4ee877cdf07b389733e4a9d79d427023fd6ddd489a32ec8954b8`
- PDF SHA-256: `6569a359b0ae113b868b36933f0d4e2f1b5feb220c95e41c3d0b90023d8e5e82`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

The separate final reviewer `/root` has approved the corrected exact-fingerprint
draft in `docs/reviews/15.md`, after the full source/proof/all-page review and
recheck of the sole precision finding. Slides remain frozen; coordinator export
is the next step. Author verification remains distinct from final review.


### Coordinator review precision (2026-10-27)

The separate reviewer `/root` checked all 29 sources and all 42 PDF pages and
requested one precision in `nonunital-counterexample`: explicitly declare p
prime before defining P. E38 and that active sentence are updated; archived
baseline comments remain byte-for-byte unchanged. The isolated build passes
with all 42 pages. The complete render manifest has been refreshed and PDF
pages 39, 40 and 41 were individually reinspected after the edit: the added
prime hypothesis is legible and no overlap, clipping or changed neighboring
layout occurs. No overfull box, missing character or undefined control appears
in the log. The current fingerprints above bind this corrected version.
The separate reviewer rechecked the correction, PDF pages 39–41, the archived
baseline and these exact fingerprints, and independently approved lecture 15.
No review finding remains. Slide edits remain paused for coordinator export.
