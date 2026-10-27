# Lecture 01: Groups, rings, ideals and Zorn

- Status: `reviewed`.
- Author: `/root`.
- Date: 2026-10-26.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section1.tex`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/01.md`.
- Preview: `build/lecture-01.pdf` (46 pages: cover, divider, 44 content frames).
- Final reviewed export: `output/pdf/lecture-01-teaching.pdf` (not approved yet).

## Sources, scope and provenance

All 18 actual page images of `sources/lectures/01-Introduction.pdf`, variant
`primary`, were read at 150 dpi. Source SHA-256:
`068d1064c5987f30c3f6f3194068a6a978508363b4218a7db0e82d84d30f4308`.
The frozen original ledger was read with `git show BASE:docs/lectures/01.md`.
It was an unaudited template, without numbered questions or a verified coverage
map. Absence of questions was not treated as verification. The entire frozen
slide input, including its commented material, remains archived as comments
below the active rewrite. No root-edition file or immutable original changed.

Source scope is retained: the introductory bibliography; group and subgroup
review; cosets, normality and dihedral examples; quotient groups and three
isomorphism theorems; cyclic/prime-order groups; automorphisms and center;
rings/subrings, ideals and quotient rings; three ring isomorphism theorems;
principal ideals/PIR/PID, zero divisors, prime/maximal ideals and annihilators;
orders/Zorn; prime separation and maximal-ideal existence. The source exercise
about quotients by subrings remains an exercise. The extra Z6 comparison was
already in the frozen teaching draft and is retained alongside the source Z15
example. The source G/Z(G) theorem, previously commented out, is now taught.

Zorn/prime-separation material genuinely occurs on source 01 pages 15-18;
its overlap with lecture 02 is intentional. Lecture 02 refers back to the
proved separation theorem and develops minimal primes, avoidance and radicals.
No part of source 01 was silently assigned away to another lecture.

## Dependencies and conventions

Prerequisites are elementary sets/maps, arithmetic/divisibility, Euclidean
division, Euclid's prime-divisor lemma, geometric rotations/reflections and
matrix operations. All needed group/ring definitions and nontrivial structural
proofs are given in this lecture. The short subgroup-of-Z lemma is inserted
before the maximality argument that uses it. Cosets precede index and normality;
quotients precede isomorphism; the first isomorphism proof precedes cyclic
classification and the induced conjugation map.

Rings are first defined generally. The main convention is unital associative
rings and unital ring homomorphisms, with commutativity stated locally.
The nZ subrings and second ring isomorphism theorem are explicitly general
(possibly nonunital) ring discussions. Subrings in that discussion need not
contain the ambient identity. Zero ring is allowed to be unital, while fields
and domains are nonzero. Ideals here are two-sided unless a side is specified.
Composition is fg=f∘g. Right cosets are Ha, with equality criterion ab^-1∈H.
No later module, radical, local-ring or length result is used.

Labels provided to the course:
`lec01:prime-disjoint-multiplicative-set`, `lec01:prime-disjoint-chain`,
`lec01:prime-disjoint-proof`, `lec01:maximal-over-ideal`,
`lec01:nonzero-spectrum`, `lec01:zorn`, `lec01:first-group-isomorphism`,
`lec01:third-ring-isomorphism`.

## Baseline question dispositions

The frozen ledger contains no numbered source question. Every page was
nevertheless audited independently. Newly detected errors and missing arguments
are resolved editorially below; no user answer or approval is inferred.
The bibliography's three bare surnames remain bare surnames rather than
invented complete book entries. This source-intent limitation has no bearing
on a mathematical claim and is stated on the bibliography frame.

## Mathematical and pedagogical decisions

| ID | Problem / source location | Edited formulation and essential argument | Frames (prefix `lec01:`) |
| --- | --- | --- | --- |
| L01-E01 | Bibliography p1 omitted; some entries only surnames. | Retain supplied titles/names and the Persian module book; explicitly leave the three incomplete entries as recorded. These are the source's reading list, not a claim to have inspected those books. | source-bibliography |
| L01-E02 | Subgroup criterion p2 stated without the general argument. | Derive identity, inverses and closure from nonemptiness and ab^-1 closure. | subgroup-test |
| L01-E03 | Bounds of n, matrix multiplication and quotient models pp2-4,7-8. | Use n≥0 for nZ, n≥1 for matrix size, n≥2 for the residue-list model; explicitly handle n=0,1 and negative n. Explain class versus representative. Matrix zero always obstructs the multiplicative group over a field. | group-examples, residue-group, integer-quotient |
| L01-E04 | Index two used before coset definition pp4-5. | Move cosets/equality/partition first; inversion identifies left/right coset counts; prove both outside cosets are G\H and deduce normality. | cosets, index-two |
| L01-E05 | Copied phrase falsely says every abelian subgroup is normal, p4. | Restore correct ambient-abelian hypothesis; derive conjugation equality using inverse g and both coset inclusions. | normal-subgroup |
| L01-E06 | Alternating D_n/D_2n and incomplete distinction of two cosets pp4-5. | Use D_2n consistently; geometric n≥3 gives distinct orientation classes and 2n normal forms. Explain the n=2 abstract four-group case separately. Check conjugation by both generators. | dihedral |
| L01-E07 | Quotient group principles p5 need construction proof. | Check product representatives using n(ama^-1)ab, then identity/inverse/associativity and the natural quotient homomorphism. | quotient-group |
| L01-E08 | Kernel/image and composition pp5-6,8 need conventions. | Prove f(e), f(g^-1), image subgroup and kernel normality. Name injective/surjective/bijective maps; declare fg=f∘g. | group-homomorphism |
| L01-E09 | Three group isomorphism statements p7 lack essential proofs. | Construct induced first map with full well-definedness, homomorphism and bijectivity; obtain HN from q^-1(qH), use restricted map kernel H∩N; construct quotient tower with kernel K/H. All displayed arrows typed. | first-group-isomorphism, first-group-proof, second-group-isomorphism, third-group-isomorphism |
| L01-E10 | Cyclic examples and prime-order claim p6 need exact order and a reason. | Use k↦a^k with kernel nZ/0 after first theorem; distinguish a^n=e from exact order. Supply coset-counting proof of Lagrange's divisibility needed for prime-order cyclicity. | cyclic-groups, prime-order-group |
| L01-E11 | Source G/Z(G)≅Inn(G), p8, was inactive in draft. | Define Aut/Inn/center, verify I_g I_h=I_gh, identify kernel of conjugation as Z(G), and apply first theorem. | automorphisms-center, inner-isomorphism |
| L01-E12 | Blanket commutative default p9 conflicts with matrix examples and later course. | Explicit editorial convention: unital associative main development; commutativity local; zero ring not excluded by unitality. Give E_11/E_12 countercalculation. | ring-conventions |
| L01-E13 | General subrings p9 versus unital default; nZ 'never unital' false. | Name general subring convention, prove criterion, show n≥2 no identity, n=1 identity1, n=0 identity0. | subring |
| L01-E14 | Left/right ideals, field and unit claims p10 need conditions. | Specify both sides, show containing1 forces whole ring, fields are nonzero, and zero ring has no proper ideal. Z⊂R not an ideal is witnessed at1. | ideals, ideal-unit |
| L01-E15 | Quotient ring p10-11 construction lacks representative check. | Expand (r+i)(s+j)-rs=rj+is+ij, explicitly using both ideal sides; identity coset stated. Preserve source subring-quotient exercise without solution. | quotient-ring |
| L01-E16 | Ring map/unit convention and first isomorphism p11. | State unital main convention and explicit general exception; prove two-sided kernel, image closure, induced multiplicativity plus underlying additive isomorphism. Surjective maps are what this course calls epimorphisms. | ring-homomorphism, first-ring-isomorphism |
| L01-E17 | Second ring isomorphism p11 involves ideal rings that may lack units. | Define I+J, construct J→(I+J)/I, prove surjectivity/kernel and apply the first theorem in the explicitly general ring setting. | second-ring-isomorphism |
| L01-E18 | Copied third ring formula p12 has undefined reversed quotient. | For I⊆J, construct R/I→R/J; kernel J/I yields (R/I)/(J/I)≅R/J. This agrees with the handwritten source's nesting. | third-ring-isomorphism |
| L01-E19 | Principal/domain definitions p12; ideal classification needed later. | State commutative/unital scope, nonzero domain, PIR versus PID. Add minimal-positive-integer argument proving all Z subgroups/ideals are dZ before use. | principal-domain, integer-ideals |
| L01-E20 | Prime properness omitted in copied/source p13; noncommutative criterion needs ideal product. | Require properness in both definitions. Define AB by finite sums, verify ideal closure, and explain equivalence with element criterion only in commutative unital case. | prime-maximal-definitions, noncommutative-prime |
| L01-E21 | Source Z15 example omitted; numerical examples pp12-13. | Prove pZ prime/maximal using Euclid and dZ classification. Restore P={0,5,10} in Z15 and its representative-independent prime test. Keep Z6 contrast from baseline. | integer-prime-examples, zero-ideal-examples |
| L01-E22 | Max⊊Spec asserted universally; maximal-prime proof p14. | Prove b=(m+ra)b∈M when ab∈M, a∉M. State possible strictness, using Z versus a field as counterchecks. | maximal-implies-prime |
| L01-E23 | Annihilator p14 before noncommutative module course. | Define left annihilator of a two-sided ideal; prove it is two-sided, with rs closure using sa∈I. Distinguish the later single-member annihilator. | ideal-annihilator |
| L01-E24 | Orders p15; maximal versus greatest; empty chains. | Define every order notion before Zorn; show proper subsets of {1,2} have two maximal but no greatest member with an editable Hasse diagram. Treat empty chain separately. | partial-order, zorn |
| L01-E25 | Prime separation pp16-17 omits chain ideal check and misuses subset/member in copied proof. | Construct nonempty poset of ideals disjoint from S; prove chain-union ideal and disjointness, use I for empty chain. P is maximal only in that poset; enlarged ideals are not members. Multiply the two selected S elements to contradict separation. | prime-disjoint-multiplicative-set, prime-disjoint-chain, prime-disjoint-proof |
| L01-E26 | Maximal-ideal consequence p17 cannot follow from arbitrary prime alone. | Retain the actual Zorn-maximal element for S={1}; then its poset is exactly the proper ideals containing I. | maximal-over-ideal |
| L01-E27 | Nonempty spectrum/maximals p18 false for zero ring. | Add R≠0; apply previous result to0 and maximal⇒prime. Explicitly compute both sets empty for R=0. | nonzero-spectrum |

## Verification references actually inspected

The algebraic constructions above were directly reconstructed, including the
counterexamples and zero/empty cases. For precise independent verification of
the existence and boundary claims, the coordinator inspected these official
primary pages on 2026-10-26:

- [Stacks, Lemma 10.17.2, tag 00E0](https://stacks.math.columbia.edu/tag/00E0),
  items1-2 and their proofs: spectrum empty exactly at the zero ring, and
  maximal-ideal existence in a nonzero commutative ring.
- [Stacks, Lemma 10.28.9, tag 05KF](https://stacks.math.columbia.edu/tag/05KF):
  maximality among ideals disjoint from a multiplicative subset implies prime.
- [Stacks, section10.3, tag 00AR](https://stacks.math.columbia.edu/tag/00AR),
  basic notions31,33,37-41: ideal-product criterion and quotient/ideal context.

These verify the indicated claims without importing localization, spectrum
topology, or unrelated syllabus topics. The source bibliography is not cited
as a mathematical verification reference because those books were not opened.

## Source coverage: primary

Every frame name below has prefix `lec01:`. One source item may span several
frames; justified prerequisite insertions are identified by the E IDs.

| PDF page | Teaching frames | Coverage / mathematical audit |
| --- | --- | --- |
| 1 | source-bibliography | Reading-list entries retained; incomplete titles left explicit (E01). |
| 2 | group-axioms, subgroup-test, group-examples | Semigroup/group/abelian/subgroup definitions, criterion and integer examples; proof completed (E02-03). |
| 3 | group-examples, residue-group | Natural multiplicative nongroup, additive/real/matrix examples; modular-addition representative check (E03). |
| 4 | group-examples, residue-group, cosets, normal-subgroup, dihedral, index-two | All containment examples, congruences, normality, D2n, subgroup/coset definition and index2 (E03-06). |
| 5 | cosets, normal-subgroup, dihedral, quotient-group, group-homomorphism | Coset equality/normal cosets, quotient group construction and maps (E04-09). |
| 6 | group-homomorphism, cyclic-groups, prime-order-group | Map types, isomorphism, finite/infinite cyclic and rotation examples, order and prime-order result (E08,10). |
| 7 | first-group-isomorphism, first-group-proof, second-group-isomorphism, third-group-isomorphism, integer-quotient | All three isomorphism theorems and Z/nZ with essential proofs/maps (E09-10). |
| 8 | integer-quotient, automorphisms-center, inner-isomorphism | Coset examples, Aut/Inn, G/Z(G) theorem and center; inactive theorem restored (E03,11). |
| 9 | ring-conventions, subring | General/unitary/commutative definitions, matrix example, subring criterion, nZ exceptions (E12-13). |
| 10 | ideals, ideal-unit, quotient-ring | Sided ideals, all examples/unit facts, quotient construction and preserved exercise (E14-15). |
| 11 | quotient-ring, ring-homomorphism, first-ring-isomorphism, second-ring-isomorphism | Quotient example, ring maps, kernel/image and two isomorphism results (E15-17). |
| 12 | third-ring-isomorphism, principal-domain, integer-ideals, prime-maximal-definitions | Third theorem corrected, PIR/domain/PID/zero-divisor definitions, maximality and pZ prerequisite (E18-20). |
| 13 | prime-maximal-definitions, noncommutative-prime, integer-prime-examples, zero-ideal-examples | Spec/Max, ideal product criterion, pZ and zero examples, restored Z15 example (E20-21). |
| 14 | maximal-implies-prime, ideal-annihilator | Max⇒prime proof, strictness qualified, annihilator definition and closure (E22-23). |
| 15 | partial-order, zorn | Every order notion, chain/upper-bound/maximal definitions, Zorn statement; empty-chain and Hasse clarification (E24). |
| 16 | prime-disjoint-multiplicative-set, prime-disjoint-chain | Multiplicative-set definition, separation theorem, Zorn poset and chain bound (E25). |
| 17 | prime-disjoint-chain, prime-disjoint-proof, maximal-over-ideal | Complete prime proof and proper-ideal maximal extension (E25-26). |
| 18 | nonzero-spectrum | Both nonemptiness corollaries, necessary nonzero hypothesis and zero boundary (E27). |

## Diagrams and visual decisions

Seven editable LTR TikZ diagrams explain the first/second/third group
isomorphism constructions, conjugation image, first/third ring isomorphisms,
and maximality in a finite poset. Each map's source, target and factorization
identity are checked in the surrounding argument. The Hasse arrows encode
inclusion and do not assert a map of algebraic objects.

Dense copied slides are split at construction/proof boundaries. The key
conventions, properness and nonzero hypotheses are highlighted in definitions
and statements. All content uses the shared Wildcat/Persian style and normal
math direction; historical draft is inactive comments.

## Author self-check and handoff

- [x] All18 actual source images read and every item mapped.
- [x] Baseline active/commented content compared; intentional overlaps recorded.
- [x] Statements, sidedness, exact quotient directions and essential proofs reconstructed.
- [x] Newly found errors resolved with reasons; no user-answer gate.
- [x] Seven editable diagrams have correct objects/arrows/identities.
- [x] Successful final isolated build and warning inspection.
- [x] All 46 rendered pages inspected in eight sheets; seven diagram pages and dense pages 10/42 additionally inspected individually.
- [x] Stable draft fingerprinted and handed to independent reviewer; edits paused.
- [x] Review feedback incorporated and final independent approval received.

The first build was interrupted by the account usage limit, leaving a truncated
auxiliary file. Only generated lecture01 auxiliary files were removed before
rebuilding; authored sources were preserved. The rebuild succeeded with no overfull, missing-character or undefined-control warnings.
All46 pages were visually checked: no clipping, unreadable formulas, incorrect
Persian direction or diagram collisions were found. The inherited shared-theme
bidi and cover-underfull messages did not correspond to visible defects.
No mathematical limitation is identified by the author. This is not independent
approval. Edits are now paused for `/root/reviewer`.

- Section SHA-256: `b897dcdea126543da86bcd5f06c4eee5aaa74f19f43d4ab6c2d236c2459fd00c`
- PDF SHA-256: `878724476269d367e27923a9f25e2831a4375a475326fcf7e53ca8d2d28bbf71`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Render evidence: `build/visual/lecture01/manifest.json`.

Next: separate final mathematical and visual review, then author corrections
if needed and reviewer recheck before export.

## Independent review corrections in progress

- L01-R01: accepted. Since bar(a) was defined as a literal set of integers,
  bar(0)=nZ and bar(m)=m+nZ are equal sets here. Replaced the false claim of
  distinct models by these equalities and distinguished integer representatives
  0 and n of one class. Affects PDF20 only.
- L01-R02: accepted. Replaced “previous frame” by an internal link naming the
  earlier integer-subgroup lemma. Affects PDF36 only.
- Rebuild/affected-page author inspection and reviewer recheck underway;
  previous hashes above are historical, not the corrected draft.

Both corrections are now incorporated; isolated rebuild passed without overfull
or missing glyphs. Corrected pages20 and36 were rendered at140dpi and inspected
individually; no clipping or direction defect. Author edits paused again.

Current corrected draft fingerprints for reviewer recheck:

- Section SHA-256: `1f127bbda0285e3182643471129c6b08dd8bf3c099f5b7f36c4a6bf36b47cd01`
- PDF SHA-256: `b21329519bb5e0bcf1ffb2cf876c05f4585e97d13fc68e339fe26b4cb6d248a0`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Reviewer `/root/reviewer` approved the corrected exact draft on2026-10-27;
L01-R01 and L01-R02 are closed in the separate review record. No further slide
change was made after recheck. The corrected fingerprints in the last section
are the exported draft; earlier fingerprints document the initial review.
