# Lecture 17: Injective and Projective Modules

- Status: `reviewed`
- Author: `/root/reviewer`
- Independent final reviewer: `/root`, report `docs/reviews/17.md`.
- Date: 2026-10-28.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section17.tex`.
- Preview: `build/lecture-17.pdf`, 31 content frames / 33 PDF pages.
- Final export: `output/pdf/lecture-17-teaching.pdf`, only after separate approval.

## Sources and scope

All 11 actual handwritten images of `sources/lectures/17 Injective and
Projective Modules.pdf`, variant `primary`, were read individually at 150 dpi.
Source PDF SHA-256:
`d381b5ff6a42d8cd90bb42662b46f414f973e53d46815da0f75c28c785da2f10`.
The shared immutable source manifest is `../../sources/manifest.json`, SHA-256
`4f5efe807bc12b8c3b4fe5f7f3258c5724639049808a35a06b9e535f07228f47`.
The complete frozen original ledger and question project Q01–Q02 were read via
`git show BASE:docs/lectures/17.md` and
`git show BASE:docs/ambiguities/lecture17/main.tex`. Starting active and
commented material was inspected. The entire baseline section is preserved as
inactive percent-prefixed comments following the rewrite; reconstruction was
checked byte-equal to the baseline. All 27 original frame labels remain active.
Original PDFs, transcription files and historical question artifacts are untouched.

Every source topic remains: projective lifting; Z and free modules projective;
three characterizations and their implications; free covers and projective
summands; Q not projective and the red marginal Hom argument; quotient-ring
actions; the corrected cyclic example and original nonfreeness exercise; both
nonfreeness consequences; arbitrary direct sums of projectives; injective
extension; Z not injective; both directions and the complete Zorn proof of
Baer's criterion. Essential missing steps are supplied within this scope.
The original nonfreeness question remains an exercise with a hint, not a
presented solution. No unrelated homological-algebra machinery is imported.

## Dependencies and conventions

- 04: kernels, images, first isomorphism theorem and module operations.
- 05–06: internal/external direct sums, summand inclusions and projections.
- 09: subset-basis definition, unique finite-support coefficients and Zorn's lemma.
- 14: `lec14:quotient-action-well-defined`, quotient action when a two-sided
  ideal annihilates a module; explicitly recalled before the cyclic example.
- 16: `lec16:short-exact-definition`, `lec16:splitting-lemma`, and the definition
  of a split short exact sequence. The exact section16 statement and proof were
  read to check that the invoked right-inverse characterization is available.
- No later injectivity/divisibility, projective resolution, Ext, tensor product,
  structure theorem for abelian groups or principal-ideal theorem is assumed.

Rings are associative and unital, modules unital LEFT modules, with no general
commutativity assumption. Composition fg=f after g. All diagram arrows are
R-linear. A basis is a subset of distinct members. For R=0, every unital module
is zero, so all lifts/extensions are zero; both the empty basis and {0} meet
the coefficient definition. Coordinate-vector arguments are explicitly for
R≠0, and the zero-ring free cover is F=P=0. Zero and empty direct sums are
handled explicitly. The ideal used in Baer's proof is LEFT, and may be zero.

## Baseline question dispositions

These are editorial decisions, not inferred user answers or claims that the
ambiguous handwriting has become certain.

| Issue / source | Editorial resolution | Justification and frames |
| --- | --- | --- |
| L17-Q01, p10 lower formula versus p11 scalar calculation | Use μ(r) in h̄(m+rn)=h̃(m)+μ(r), where μ:R→J extends θ:I→J. Remove provisional notices; give full well-definedness and both linearity checks. | rn lies in N, whereas μ has domain R. Page11 itself uses the scalar differences r1−r2. The typed scalar formula is independently justified by the completed proof. `baer-larger-extension`, `baer-well-defined`, `baer-larger-linearity`, E23–E25. |
| L17-Q02, p5 bottom cyclic ring/subscript and red denominator | Choose the valid Z6-module example Z6≅Z2⊕Z3, with the actions and an elementary bijective linear map proved. | The right side has six elements, so this cyclic decomposition requires order six. The map k mod6↦(k mod2,k mod3) has zero kernel; 3a+4b supplies a preimage. This establishes a corrected example without claiming to settle the literal digit. Original nonfreeness exercise retained. `quotient-ring-module`, `z6-decomposition`, `z6-projective-nonfree`, E11–E13. |

No mathematical claim in the teaching draft is deferred for a reply. The frozen
question history remains available in the original baseline artifacts.

## Mathematical and pedagogical changes

Frame suffixes use prefix `lec17:`. Every frame has accurate source comments;
substantive changes have matching `% Editorial:` identifiers.

| Decision | Source issue / location | Edited formulation and independently checked argument | Frames |
| --- | --- | --- | --- |
| L17-E01 | pp1–11 implicit conventions / zero boundary | Announce unital LEFT modules, composition, subset bases, zero module and zero-ring cases; no hidden R≠0 convention. | conventions |
| L17-E02 | p1 integer lift linearity implicit | ψ(n)=nm; additivity/scalar identity and φψ(n)=f(n). | integers-projective |
| L17-E03 | p2 free lift asserted by extension | Unique finite-support coefficients give well-definedness; addition and left product ar_i give linearity; evaluate φψ on a general finite sum. | free-is-projective |
| L17-E04 | p3 identity lift⇒split | qs=id and precise earlier splitting lemma, with the concrete isomorphism (m,p)↦α(m)+s(p). | projective-implies-split |
| L17-E05 | p3 free module on a set presupposed | F=R^(P), coordinate operations, x_p generation and coefficient independence; q((r_p))=Σr_pp linear and onto. Separate R=0, F=P=0. | free-cover |
| L17-E06 | p3 free cover and remark | Kernel short exact sequence splits under condition2; its construction itself works for every module. | split-free-cover |
| L17-E07 | p4 abstract isomorphism treated as literal pairs | Use i:P→F, π:F→P with πi=id, lift fπ, and φui=fπi=f. Preserve both corollaries, note isomorphism transport. | summand-implies-projective, summand-proof-conclusion |
| L17-E08 | p5 summand of projective asserted | Repeat the retract argument for any projective Q, not only free Q. | projective-summand-corollary |
| L17-E09 | p5 rational coefficients / quantifiers | Let b_i^(n) depend on n; every fixed a_i divisible by every n, choose n>|a_i| for nonzero a_i. Contradict injectivity on (0,1). | rationals-not-projective, rationals-coefficients |
| L17-E10 | p5 red marginal Hom(Q,F)=0 omits final implication | After v(1)=0, use b v(a/b)=0 and coefficientwise torsion-freeness of a free Z-module. Thus v=0, excluding a Q summand. | rationals-coefficients |
| L17-E11 | p5 quotient action reminder | Specify a two-sided annihilating ideal; reference proved14 action. State the actual reduction actions on Z2 and Z3 over Z6. | quotient-ring-module |
| L17-E12 | p5 ambiguous cyclic example/Q02 | Corrected Z6 example, complete map, representative independence, linearity, kernel6Z and explicit surjectivity formula. | z6-decomposition |
| L17-E13 | pp5–6 nonfreeness exercise and consequences | Z6 regular module free, hence both summands projective; preserve nonfreeness as exercise with annihilator/empty-basis hint; both consequences explicitly follow after that exercise. | z6-projective-nonfree, nonfree-consequences |
| L17-E14 | p6 forward direct-sum implication | Coordinate inclusion/retraction makes each Pj a projective summand; empty-index case explicit. | projective-direct-sum |
| L17-E15 | p6 sum of free modules asserted | Union of coordinate-included basis subsets generates by finite support; project a finite relation to each coordinate for independence. Distinctness and R=0 cases explicit. | free-direct-sum |
| L17-E16 | p6 regrouping/remark | Coordinate regrouping and inverse preserve finite support; sum is a free summand. Reminder strengthened correctly to all modules using the already proved free cover. | projective-direct-sum-converse |
| L17-E17 | p7 Hom(Q,Z)=0 final step | First ψ(1) divisible by every positive integer; then bψ(a/b)=0 in torsion-free Z. No extension of id_Z. | integers-not-injective |
| L17-E18 | p8 Baer quantifier and forward implication | Every LEFT ideal including0; inclusion is a module mono. State the zero-ideal extension explicitly. | baer-criterion |
| L17-E19 | pp8–9 order on varying domains implicit | Objects are pairs(D,h), initial h0=fφ^-1 on Imφ; precise extension order and partial-order checks. | baer-partial-extensions |
| L17-E20 | p9 chain union closure and linearity asserted | Nonempty chain union; comparable domains contain any finite selection, agreeing maps give well-defined linear union. Restriction/upper-bound identities; initial pair bounds empty chain; then Zorn. | baer-chain-upper-bound |
| L17-E21 | pp9–10 associated ideal closure omitted | (r−s)n closure and (ar)n=a(rn), so LEFT ideal; 1 outside and I may be0. | baer-maximal-extension |
| L17-E22 | p10 θ linearity asserted | Additive and θ(ar)=h̃(a(rn))=aθ(r) before applying hypothesis; μ:R→J extends θ. | baer-ideal-extension |
| L17-E23 | p10 μ(rn) ill-typed/Q01 | Correct scalar μ(r), domain K=M̃+Rn; explain why nonunique presentations require proof first. | baer-larger-extension |
| L17-E24 | p11 well-definedness | Equal presentations imply r1−r2∈I; μ|I=θ yields exactly equality of values. | baer-well-defined |
| L17-E25 | p11 linearity merely asserted | Evaluate both addition and a(m+rn)=am+(ar)n; use μ(ar)=aμ(r), no commuting factors. μ(0)=0 gives restriction. | baer-larger-linearity |
| L17-E26 | p11 maximality/conclusion | n=1n∈K outside M̃ proves strictness; extension lies in Σ; contradiction forces domainN, then h̃φ=f on every m. | baer-maximality-contradiction |

All arguments above were reconstructed directly using the named earlier
results; no external theorem is imported and no claim is attributed to an
uninspected web search result. The cyclic calculation and the general
noncommutative Zorn-extension proof provide the actual mathematical evidence.

## Source coverage: primary

| PDF page | Teaching frame suffixes | Accounting |
| --- | --- | --- |
| 1 | projective-definition, integers-projective | Definition, lifting diagram and integer example retained; linearity completed. |
| 2 | free-is-projective, projective-characterizations | Free theorem and exactly the three source conditions; lift and coefficients explicit. |
| 3 | projective-implies-split, free-cover, split-free-cover | Identity lift, concrete free construction, kernel sequence and splitting. |
| 4 | summand-implies-projective, summand-proof-conclusion | Projection/inclusion proof and both corollaries, corrected abstract-isomorphism handling. |
| 5 | projective-summand-corollary, rationals-not-projective, rationals-coefficients, quotient-ring-module, z6-decomposition, z6-projective-nonfree | General summand result, full rational proof and red Hom alternative, quotient reminder, corrected cyclic example and retained exercise. |
| 6 | nonfree-consequences, projective-direct-sum, free-direct-sum, projective-direct-sum-converse | Both nonfree conclusions, both direct-sum directions, necessary free-sum lemma, image-free reminder. |
| 7 | injective-definition, integers-not-injective | Definition/diagram and full Z counterexample. |
| 8 | baer-criterion, baer-partial-extensions | Criterion, forward inclusion diagram, start of reverse extension problem and partial domains. |
| 9 | baer-partial-extensions, baer-chain-upper-bound, baer-maximal-extension | Initial pair, partial order, chain bound, Zorn/maximal extension; missing checks completed. |
| 10 | baer-maximal-extension, baer-ideal-extension, baer-larger-extension | Associated left ideal, θ and μ types, corrected larger extension formula. |
| 11 | baer-well-defined, baer-larger-linearity, baer-maximality-contradiction | Source equality calculation, explicit linearity/restriction and strict maximality contradiction. |

The opening conventions frame applies to all pages; no source item is omitted.

## Proof diagrams and visual decisions

Seven editable LTR TikZ-CD diagrams: projective lift; identity lift splitting;
free-summand lift through i and π; injective extension; impossible extension
Z⊂Q; forward Baer inclusion; θ extended from a left ideal. All arrow types and
path identities checked. In particular, the free-summand square uses fπ:F→N
and u:F→M, not an unjustified equality F=A⊕P. Shared Persian fonts, centered
mathematics and normal readable text size are retained; no shrink option or
shared configuration change.

## Author self-check and handoff

- [x] Every actual source page and both frozen questions read; all items accounted for.
- [x] All 27 baseline labels retained; inactive baseline reconstruction byte-equal.
- [x] Hypotheses, left order, zero/empty cases, necessary definitions and dependencies checked.
- [x] Critical proofs and all seven diagram identities reconstructed directly.
- [x] Original nonfreeness exercise preserved; historical ambiguities editorially resolved.
- [x] Final isolated build passes: 33 pages, no overfull, missing-character or undefined-control diagnostic.
- [x] All 33 pages individually inspected at 125 dpi; all seven diagrams checked.
- [x] Final diagram on PDF page11 rerendered individually; all other final page images are byte-identical to the inspected render.
- [x] Stable draft frozen and handed to root for separate final mathematics and visual review.
- [x] L17-R01 incorporated; root independently rechecked corrected16–18 and approved the exact final draft.

Render evidence: `build/visual/author17-r01/manifest.json` (all 33 pages),
with the earlier all-page inspection in `build/visual/author17/`. Final page11
replaces the crossing-arrow layout by a noncrossing three-node lifting diagram;
its domains and path identities remain unchanged. Source archive and all27
baseline labels were verified again after the final change. Inherited shared
bidi endL/endR diagnostics appear across the deck; the actual Persian and LTR
rendered content was inspected and is correct.

Final stable fingerprints from `python3 scripts/edition_status.py 17 --fingerprint`:

- Section SHA-256: `083031bdfcb62a4a1807f40a511813abb8e1b0579668ea1f020a41ea74586bc4`
- PDF SHA-256: `bf5c40f856f21de0627df3f685bf5ef8a224427695e3a6853eb2c8e989c5b599`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

Reviewer correction L17-R01 (2026-10-28), E12: the active representative
sentence now says «تغییر k به اندازهٔ مضربی از 6», specifying addition of a
multiple of6 rather than replacement by such a multiple. Only this active
phrase changed. Rebuild passed; corrected PDF page17 and neighbors16/18 were
individually inspected at125dpi. Updated full render is
`build/visual/author17-r01/manifest.json`. Returned for independent recheck;
no approval inferred.

Last action (2026-10-28): L17-R01 implemented; source/PDF refrozen and edits paused.
Independent approval (2026-10-28): root's `docs/reviews/17.md` approves the
exact three final fingerprints above after full mathematics, all33 pages,
all seven diagrams and the corrected16–18 recheck. Author/reviewer identities
are distinct. No source change followed approval.

Next action: coordinator exports the approved PDF and both records. This
metadata update does not rebuild or alter the approved section/PDF.
