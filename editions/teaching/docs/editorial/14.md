# Lecture 14: Primitive rings and annihilators

- Status: `reviewed`.
- Author: `/root`.
- Date: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section14.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/14.md`.
- Preview: `build/lecture-14.pdf`, 26 PDF pages / 24 content frames.
- Final reviewed PDF: `output/pdf/lecture-14-teaching.pdf`, independently approved exact draft.

## Source, scope and dependencies

All five actual handwritten images of `sources/lectures/14 Primitive Rings.pdf`,
variant `primary`, were read at 150 dpi. Source SHA-256:
`83dda1c8822322a97ba218116b737f14c55248020aa96b41025a0cc2933e22c6`.
The complete frozen original lecture ledger and Q01-Q03 question source were
read via `git show BASE:...`; all active and commented starting material was
inspected. That input is preserved verbatim as inactive comments after the
rewrite. Original PDFs, original slides and historical question artifacts are
unchanged. Historical questions have editorial resolutions here, not purported
user answers. No pending-user notice remains in active teaching slides.

All source topics are retained: module and element annihilators, faithfulness
and all three examples, simple rings and examples/center, simple versus simple
regular module, simple versus semisimple, primitive rings/ideals, simple implies
primitive, maximal element annihilator, commutative primitive iff field and
primitive ideals as annihilators. Source proof prompts essential to these
theorems are completed. The outside-course false End example is explicitly
corrected by its finite-rank quotient in countable dimension, with short direct
proofs. This preserves the source's stated distinction rather than asserting
an unproved or false example. No new course subject is imported.

Dependencies: 04 kernels/first isomorphism/quotient actions; 05 maximal existence
for finitely generated modules, submodule correspondence, maximal quotient
criterion; 07 End multiplication fg=f composed with g; standard vector-space
basis extension (a linear-algebra/Zorn prerequisite, not a theorem proved in
lecture 09); 11 semisimple modules have both chain conditions when
finitely generated, hence a unital semisimple regular ring is left Artinian.
The relevant 05/11 prerequisites are independently approved. No Jacobson
radical, Nakayama, density theorem or later result is assumed. The matrix
simplicity proof is supplied directly, independently of 12's classification.

Conventions: associative unital rings, unital LEFT modules; commutativity is
local in the field characterization; a simple ring is NONZERO and unital;
simple modules are nonzero; maximal left ideals and primitive ideals proper.
The zero ring is not primitive because it has only the zero unital module.
The zero module over it is faithful, consistent with the annihilator definition.
`Ann_R(m)` is only a left ideal, `Ann_R(M)` two-sided. Hom into End_Z means
endomorphisms of the additive group, without an unsupported pointwise R-action.

## Historical question dispositions

| ID / source | Editorial resolution | Reason and frames |
| --- | --- | --- |
| L14-Q01, p2 matrix example | Require n>=2 in the proper nonzero last-column-zero left ideal example. | E11 is nonzero in J while identity is outside; for n=1 J=0. `simple-ring-vs-module`, E08. |
| L14-Q02, p2 bracketed outside-course End example | E itself is not simple. Replace the advertised simple nonsemisimple example by S=End_F(V)/F where F consists of finite-rank operators and V has countable infinite dimension. Explicitly identify the corrected quotient, prove its simplicity and non-Artinian property. | F is a nonzero proper two-sided ideal. Every infinite-rank T admits A,T,B with ATB=1. Infinite block projections give strict descending left ideals in S. `simple-vs-semisimple`, `quotient-end-simple`, `quotient-end-not-semisimple`, E09. |
| L14-Q03, p5 action quantifier/final subscript | Define (r+P)m=rm for ALL r in R and use Ann_(R/P)(M) throughout. | Representatives must range over the entire ring; P=Ann_R(M) kills their differences. The acting quotient is R/P. `quotient-action`, `quotient-action-well-defined`, `quotient-simple`, `quotient-faithful`, E16-E18. |

The broader source-intent uncertainty is retained in the frozen history, but
all mathematics used in this edited lecture has a justified formulation.
No source-version choice or mathematical limitation is deferred for a reply.

## Mathematical/editorial decisions

Frame suffixes below use prefix `lec14:`. Every frame has exact source comments
and matching `% Editorial:` markers.

| ID | Source issue | Completion / correction and verification | Frames |
| --- | --- | --- | --- |
| L14-E01 | p1 ideal proof omits additive closure | Show zero, (a-b)m, (ra)m and (ar)m= a(rm), retaining correct sides. | module-annihilator |
| L14-E02 | p1 element annihilator/intersection | Prove left-ideal closure and pointwise intersection identity; Ann(0)=R. | element-annihilator |
| L14-E03 | p1 examples lack size/annihilator calculations | All integer examples have Ann=nZ for n,k>=1; includes n=1 zero examples, which are not faithful over Z. | faithful-module |
| L14-E04 | p1 meaning of faithfulness | Construct rho:R→End_Z(M), prove kernel/action identities; quotient representation injective. Not End_R(M) for noncentral scalars. | faithful-representation |
| L14-E05 | p2 simple definition permits zero | State nonzero unital convention and verify division-ring simplicity. | simple-ring |
| L14-E06 | p2 matrix example asserted | Nonzero entry isolated by matrix units, multiplied in order by its inverse to obtain all units Ekl and identity. No commutativity of D. | matrix-simple-proof |
| L14-E07 | p2 center-field assertion | Rc is a nonzero two-sided ideal for central nonzero c; dc=cd=1. Compute c(dr-rd)=0 to show inverse central. | simple-center |
| L14-E08 | p2 left-ideal distinction/Q01 | n>=2, additive/left closure, nonzero E11, properness, E11E1n outside J. | simple-ring-vs-module |
| L14-E09 | p2 false outside-course example/Q02 | Correct to the quotient; prove finite-rank ideal closure, nonzero properness, infinite-rank identity factorization, strict descending principal left ideals of tail projections. Thus simple but not semisimple. | simple-vs-semisimple, quotient-end-simple, quotient-end-not-semisimple |
| L14-E10 | p2 primitive definitions | Left convention, nonzero simple modules, proper primitive ideals, zero-ring boundary explicit. | primitive-definitions |
| L14-E11 | pp2-3 existence/simple quotient prompts | R=R1 finitely generated and nonzero, so apply proved maximal existence; correspondence gives simple R/I. Its two-sided annihilator is not R by 1(1+I). Distinguish I=Ann(1+I) from Ann(R/I). | simple-implies-primitive, simple-quotient-faithful |
| L14-E12 | p3 maximal annihilator remark | Cyclic surjection theta:r→rx has kernel Ann(x); first isomorphism and maximal quotient criterion supply the conclusion. In commutative case quotient is a field. | simple-element-maximal |
| L14-E13 | pp3-4 equality left as why | For a annihilating x and m=rx, arx=rax=0 by commutativity. Hence Ann(x)=Ann(M)=0 and R is a field. Reverse implication via simple implies primitive. | commutative-primitive-field, commutative-primitive-proof |
| L14-E14 | p4 characterization | State both directions with properness and ring-action factorization diagram. | primitive-ideal-characterization |
| L14-E15 | p4 restricted action/why | Verify associativity/unit and distribution from q, identical submodule sets by surjectivity, annihilator via full chain of equivalences. | primitive-ideal-restriction, primitive-ideal-annihilator |
| L14-E16 | p5 quotient action/Q03 | Representatives r in R, independence via P killing differences; verify BOTH distributivities, associativity and identity before using module simplicity. | quotient-action, quotient-action-well-defined |
| L14-E17 | p5 same submodules | State both closure conditions, equality of actions and surjective representatives, yielding unchanged simple-module lattice. | quotient-simple |
| L14-E18 | p5 final subscript/Q03 | Full iff calculation gives Ann_(R/P)(M)=0; finish primitive quotient/ideal conclusion. | quotient-faithful |

## Reference actually inspected

For E09, inspected T. Y. Lam, *A First Course in Noncommutative Rings*, second
edition (2001), section 3, the second nonartinian-simple-ring example in
the discussion after equation (3.14), printed pp40-41 (PDF pages58-59),
[book PDF](https://ebooks.karbust.me/Mathematics/T.%20Y.%20Lam%20-%20A%20First%20Course%20in%20Noncommutative%20Rings%20%282001%29%20%5B978-1-4419-8616-0%5D.pdf),
on 2026-10-27. The example verifies the countable-dimensional endomorphism
quotient construction. Its argument and the lecture's tail-projection chain
were reconstructed directly with field scalars and fg=f composed with g.
Only this locator is used; the source's outside-course designation remains.
Other proofs are elementary direct completions of the handwritten arguments.
No claim is attributed to an uninspected search snippet.

## Source-page coverage

| Page | Teaching frame suffixes | Accounting |
| --- | --- | --- |
| 1 | module-annihilator, element-annihilator, faithful-module, faithful-representation | Both annihilators, ideal/intersection proofs, faithfulness and all three examples; explanatory action diagram added. |
| 2 | simple-ring, matrix-simple-proof, simple-center, simple-ring-vs-module, simple-vs-semisimple, quotient-end-simple, quotient-end-not-semisimple, primitive-definitions, simple-implies-primitive | All definitions/examples/remarks and start of theorem retained; matrix/center proofs completed; false End example corrected explicitly. |
| 3 | simple-quotient-faithful, simple-element-maximal, commutative-primitive-field, commutative-primitive-proof | Simple quotient faithfulness, nonzero element annihilator, commutative field theorem and essential equality proof. |
| 4 | commutative-primitive-proof, primitive-ideal-characterization, primitive-ideal-restriction, primitive-ideal-annihilator | Finish field theorem; primitive ideal iff annihilator, first direction with restricted action and kernel. |
| 5 | quotient-action, quotient-action-well-defined, quotient-simple, quotient-faithful | Correct all representatives/subscripts, full action construction, unchanged submodules and faithfulness; no deferred step. |

No source item is omitted. Old pending-suffixed labels are retained as aliases
alongside accurate active labels, preserving incoming references without
carrying old provisional wording into visible slides.

## Diagrams, self-check and stable handoff

Four editable LTR TikZ diagrams explain the faithful quotient representation,
identity factorization ATB, cyclic quotient map, and primitive quotient action.
Each has exact domains/codomains and checked commuting paths; composition order
is consistent with the global convention. Text and equations retain shared
fonts and standard readable size. No shared configuration changed.

- [x] All five actual source images, complete frozen ledger and Q01-Q03 inspected.
- [x] Every source item accounted for; outside-course repair clearly identified.
- [x] Hypotheses, ideal sides, noncommutative order, actions and zero/proper cases checked.
- [x] Critical proofs and all four diagrams reconstructed directly.
- [x] Isolated build passes with 26 pages, no overfull/missing/undefined diagnostic.
- [x] All 26 pages inspected in seven sheets; changed mixed-direction formula/wording repaired.
- [x] Final pages 6, 10-13, 17-18, 20 and 25 individually inspected after final build; all four diagrams and changed neighbors checked.
- [x] Stable handoff to /root/reviewer with exact final fingerprints on 2026-10-27; author edits paused.
- [ ] Independent approval and any required correction/recheck.

Render evidence: `build/visual/lecture14/manifest.json`. Initial inspection found
a Persian formula label better expressed as mathematical entry conditions; it
was replaced. Final review also makes the finite-rank ideal estimates explicit.
No mathematical limitation identified by the author; independent approval is
not claimed. Next: separate final review and correction/recheck if required.

- Section SHA-256: `8f24508d47e001a1638b15691d255eed73810838a7cbfcd4078d83cb2cc99c89`
- PDF SHA-256: `a1958bb07e68004a96336d4c08660ddb44b4dde614139288c6dd8e50208d2d72`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Independent acceptance

The separate final reviewer `/root/reviewer` approved the stable lecture on
2026-10-27 with no required correction; see `docs/reviews/14.md`. All five
source pages, Q01-Q03, 24 content frames, 26 PDF pages and four diagrams were
independently checked. Source/PDF/configuration fingerprints match that report.

Integration metadata correction (2026-10-28): basis extension in E09 is a
standard vector-space prerequisite; lecture 09 defines bases but is not cited
as proving that extension theorem. Slides, mathematics and approved PDF are
unchanged.
