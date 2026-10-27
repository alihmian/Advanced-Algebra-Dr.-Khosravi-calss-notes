# Lecture 10: Finite bases and chain conditions

- Status: `reviewed`.
- Author: `/root`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section10.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/10.md`.
- Preview: `build/lecture-10.pdf` (23 PDF pages,21 content frames).
- Final reviewed PDF: `output/pdf/lecture-10-teaching.pdf`, not exported yet.
- Section SHA-256: `7c29fb5bfdfeeade2c3f717319285ff85baab16ddd37370b58ce6fc95f895bbc`
- PDF SHA-256: `c1b095216ee2895e7abade7b4b62a56512f36413110ca2fa16b896f703275b2b`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Source and teaching scope

All8 actual handwritten page images of `sources/lectures/10 Notherian and
Artinian modules.pdf`, variant `primary`, were inspected at150dpi.
SHA-256: `8359444a0e757fb92e9d8f23ed008ab10fc3c6ea4004c9f38ce74bc891ed9e1a`.
The frozen original ledger and ambiguity TeX Q01-Q03 were read. The historical
reply “put it in question PDF” was a request for an artifact, not a mathematical
answer. All three issues are resolved here by editorial authority, without
attributing a new answer to the user. Full frozen slide input remains as
inactive comments; originals and their question records are unchanged.

Retained scope: real numbers over Z and Q; finite free coordinates, finiteness
and invariance of basis size; Noetherian/Artinian conditions and all examples;
Prüfer group and subgroup classification; three equivalent Noetherian criteria;
finite generation by finite subfamilies and finite cogeneration. The alternative
finite-generation characterization remains the source exercise. Opening free
material intentionally continues09 while belonging to this numbered source.
No source item is omitted or reassigned to11.

## Dependencies and boundary conventions

Unital left modules over associative unital rings, as in04. A basis is a subset
of the module with distinct members in each finite relation, consistent with09.
`lec09:coordinate-map` supplies basis/finite-support coordinates. Rings need not
be commutative for coordinate maps or the chain criteria. The determinant proof
specifically requires a commutative ring with1≠0. Finite support and the chain
union construction use04; integer subgroups use `lec01:integer-ideals` and
Bézout's elementary arithmetic. No later length, projectivity, injectivity or
Noetherian-ring theorem is used.

Zero ring is explicitly checked: every unital module over it is0, and a basis
as a subset may be empty or {0}. Thus finiteness still holds (at most one member),
but equal cardinalities of bases do not. The proof by a coefficient1 is restricted
to R≠0. The zero module over a nonzero ring has only the empty basis. Empty
sums are0 and empty intersections equal the ambient module; zero is both
finitely generated and finitely cogenerated.

## Baseline question dispositions

| ID / source | Editorial resolution | Justification and frames |
| --- | --- | --- |
| L10-Q01, pp2-3, rank/basis size | Add commutative1≠0 explicitly and explain the zero-ring counterexample separately. | Padding inverse matrices yields determinant1=0, a contradiction precisely in a nonzero ring. Subset bases empty and {0} of the zero-ring zero module have different sizes. `equal-bases`, `equal-bases-determinant`, `finite-basis-conclusion`. |
| L10-Q02, pp5-6, Prüfer subgroup scope | Prove full classification0, G_n(n≥1), or P_p. Measure exponents only in reduced nonzero classes with p∤a. | Reduced element has order p^n and generates G_n by Bézout. A bounded set of exponents has a maximum and yields G_n; unbounded exponents force every G_k and the whole group. `prufer-bezout`, `prufer-classification`, `prufer-classification-outline`. |
| L10-Q03, p7 final index | Use actual locations n_i∈M_(j_i) and K=max{j_i}, not the number of generators. | All generators lie in M_K, hence N=M_K, contradicting the next strict chain step. `noetherian-maximal-index`. |

The older pending comments are replaced by resolved editorial markers in the
active source; the literal historical comments remain in the archived input.
No pending-user-approval notice remains in active slides.

## Mathematical/editorial changes

| ID | Source/problem | Essential completion / correction | Frame suffixes, prefix lec10: |
| --- | --- | --- | --- |
| L10-E01 | p1 outside-course real-module remark relies on a substantial theorem with a confused name. | Give direct coefficient proof: if R as Z-module had basis element e, e=2(e/2) forces integer coefficient1=2c. Retain Hamel basis fact with the short Zorn mechanism. Do not invoke or teach Nielsen-Schreier. | real-modules |
| L10-E02 | p1 finite-free map ends at an ellipsis. | Verify left-linearity, generation⇒surjection, independence⇒zero kernel; display coordinate inverse and both identities, including n=0. | finite-free |
| L10-E03 | pp1-2 finite basis support proof uses coefficient1. | Form common finite support T of finite generators, then show e outside T creates a relation with coefficient1. Name R≠0 for that argument, handle zero ring separately using subset convention. Coordinate triangle commutes. | finite-basis-supports, finite-basis-conclusion |
| L10-E04 | pp2-3 missing nonzero condition and matrix conventions. | R commutative1≠0, finite bases by earlier result, column coordinates A:n×m,B:m×n, AB=I_n,BA=I_m. For m<n pad with zeros to n×n, compare determinants, contradict1≠0; reverse roles if n<m. | equal-bases, equal-bases-determinant |
| L10-E05 | p4 examples assert chain properties without key reasons. | Show ascending dZ stabilizes via decreasing positive divisors, descending2^jZ is strict, finite groups by cardinalities, Q's two strict chains, finite-dimensional spaces by dimension. No unrelated exercise is solved. | integers, chain-examples |
| L10-E06 | p5 Prüfer definition and first chain facts. | Define A=Z[1/p], quotient P_p=A/Z and G_n generated by1/p^n, including G_0=0. Verify subgroup/order p^n, strict inclusion and union. Square uses multiplication byp on residue groups and actual inclusions of G_n. | prufer-definition, prufer-chain |
| L10-E07 | pp5-6 false unrestricted finite-subgroup claim. | Reduced representations, exact element order, Bézout generator; bounded versus unbounded exponent proof yields full three-case classification. | prufer-bezout, prufer-classification-question (alias prufer-classification) |
| L10-E08 | p6 Artinian conclusion lacks a complete implication. | In a descending chain either all terms P_p or a first proper finite G_n occurs; only finitely many later strict size decreases are possible. Ascending G_n is strict, so not Noetherian. | prufer-classification-outline |
| L10-E09 | pp6-8 Noetherian equivalences. | Keep exact three conditions and justify generator-adjoining proof, maximal-family proof, and applying maximal condition to the chain. Editable dependency triangle names proof mechanisms, not maps of modules. | noetherian-criteria, noetherian-finite-generation, noetherian-acc |
| L10-E10 | p7 union and stopping index. | Verify union is a submodule, choose K=max of actual generator locations, and show N=M_K contradicts M_(K+1). Inclusion diagram shows finite containment mechanism. | noetherian-maximal-family, noetherian-maximal-index |
| L10-E11 | p8 generation/cogeneration definitions. | Preserve alternative generation exercise; state empty-family conventions and the zero module boundary. | finite-generation-family, finite-cogeneration |

The source and baseline exercises do not require the outside-course free-abelian
subgroup theorem. Direct real-number proof is the smallest completion needed
for the retained claim. The substantial theorem is not cited as though proved.

## Verification reference actually inspected

Inspected [Stacks, Lemma10.15.8, tag0FJ7](https://stacks.math.columbia.edu/tag/0FJ7)
on2026-10-27: in its commutative-algebra setting, isomorphic finite free modules
over a nonzero ring have the same rank. The deck uses the source's independent
padding/determinant proof rather than importing the reference's previous lemma.
Prüfer and chain arguments are reconstructed directly from the supplied source
with explicit case boundaries; no uninspected reference is claimed for them.

## Source-page coverage

| Page | Frames (lec10: suffixes) | Audit |
| --- | --- | --- |
| 1 | real-modules, finite-free, finite-basis-supports | All outside-course remarks/finite coordinate map/theorem retained; direct proofs completed, attribution corrected. |
| 2 | finite-basis-supports, finite-basis-conclusion, equal-bases | Finite support and E=T argument complete; Q01 boundary handled. |
| 3 | equal-bases-determinant | All inverse matrix sizes/padding/products/determinant steps verified. |
| 4 | chain-conditions, integers, chain-examples | Both definitions and every source example retained with essential justification. |
| 5 | prufer-definition, prufer-chain, prufer-bezout, prufer-classification-question | Definition, all G_n properties, Bézout and corrected subgroup scope; Q02 resolved. |
| 6 | prufer-bezout, prufer-classification-question, prufer-classification-outline, noetherian-criteria | Bounded/unbounded cases, DCC/ACC conclusions and equivalence theorem all complete. |
| 7 | noetherian-finite-generation, noetherian-maximal-family, noetherian-maximal-index | All implications begun on sourcep7 complete, correct shared chain index; Q03 resolved. |
| 8 | noetherian-acc, finite-generation-family, finite-cogeneration | Remaining implication, both definitions, intended exercise, and empty/zero conventions retained. |

## Visual design and self-check

Five editable LTR TikZ diagrams explain finite coordinates, finite-support
inclusion, the Prüfer subgroup square, proof dependencies and the common chain
index. All module-map/inclusion diagrams are typed and their identities checked;
the proof triangle is explicitly identified as logical implications. Persian
labels in the proof triangle and mathematical coordinate notation avoid the
mixed-direction English wording found in the first author render.

- [x] All8 actual source images and frozen ledger/Q01-Q03 inspected.
- [x] Every source item and exercise accounted for; no historical answer invented.
- [x] Nonzero and commutative hypotheses, subset-basis convention and empty/zero cases checked.
- [x] All critical proofs and five diagram meanings reconstructed.
- [x] Final isolated build passes, no overfull/missing/undefined warnings.
- [x] All 23 rendered pages checked; final changed pages 4, 6, 13, 17, 20 and 23 inspected individually, including all five diagrams.
- [x] Stable handoff to /root/reviewer on 2026-10-27; author edits paused.
- [x] Separate approval on 2026-10-27; all 23 pages, five diagrams and critical proofs independently checked with no correction.

Initial all23-page render was inspected in four sheets. It found mixed-direction
English diagram labels on pages4/17; these were corrected and the final rerender
was inspected along with the added empty-intersection convention on page23.
All five diagrams and neighboring proof frames are unclipped and legible. No mathematical limitation identified
by author; independent approval is not claimed.
