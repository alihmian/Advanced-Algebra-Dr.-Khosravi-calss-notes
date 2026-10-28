# Lecture 19: Tensor products

- Status: `reviewed`
- Author: `/root/author04`
- Author pass: 2026-10-27.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section19.tex`.
- Frozen ledger: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/lectures/19.md`.
- Frozen question source: `git show 5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2:docs/ambiguities/lecture19/main.tex`.
- Independent final reviewer: `/root/reviewer`; report `docs/reviews/19.md`.
- Author preview: `build/lecture-19.pdf`, 31 pages (cover, divider, 29 content frames).
- Final reviewed export: `output/pdf/lecture-19-teaching.pdf` (coordinator only, after approval).
- Section SHA-256: `a30205316e21afc2c9754348e5e80bbe9ba9d0feef5622e8c28d27d47cd9a7cc`
- PDF SHA-256: `ef473ee17a4d71563b7c8a7bee5bfb272c79e6b6bea115aacc492518283d553c`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

## Source and complete scope

Primary source: `sources/lectures/19 Tensor product .pdf`, 12 pages,
SHA-256 `6c8d8eb0a654e5fd438815c3f0661c9a00f5157c02fa284ad88bcf3e3babdaba`.
The source checksum was recomputed. All 12 actual handwritten page images
were read individually at 150 dpi from
`build/source-pages/lecture-19/primary/page-01.png` through `page-12.png`.
The frozen ledger and complete one-question source were read as well.
The 33-frame baseline transcription is preserved fully commented after the
active teaching lecture, as historical editorial evidence.

Every source subject is retained: free abelian group and relation quotient,
identities, balanced maps and universal property, both rational examples,
induced maps/composition, both zero examples, both unsolved source problems,
right exactness in both positions, split preservation, and finite direct-sum
distribution over Z. No source item is omitted or deferred. The source's
proof-internal why-prompts for balance are supplied because they are essential
to the taught theorem. The Prüfer and gcd questions remain EXERCISES without
solutions in the slides.

The Q tensor Q example is a proved source example, not an exercise. The final
direct-sum corollary has Z under the tensor and a group isomorphism in the
actual handwriting, so that scope is retained instead of silently presenting
an arbitrary-R corollary. No lecture 20 action/associativity result is used.

## Dependencies, side conventions and stable downstream labels

- R is associative unital; A_R is a unital RIGHT module and _R B a unital
  LEFT module. No commutativity or nonzero-ring hypothesis is imposed.
- A tensor over a general ring is an ABELIAN GROUP. Universal and induced
  maps are group homomorphisms. Additional R/S actions are not assumed;
  lecture 20 introduces and proves them separately.
- Lecture 04: quotients, kernel/image, finite direct sums and canonical maps.
  Lecture 08: universal-property factorization and direct-sum maps.
  Lecture 09: finite-support free sums; the specific free abelian group
  Z^(A×B) is explicitly constructed here, so no unspecified free cover is
  assumed. Lecture 10: Bezout and the Prüfer group's notation.
- Lecture 16: exactness, short exactness and splitting with a section or
  retraction of the PARTICULAR maps. Its linear proofs apply to right
  modules too; output abelian groups are Z-modules. No later flatness,
  tensor associativity or Hom-tensor adjunction is needed.
- Every signed multiple n(a tensor b) uses n in Z. This is established before
  arbitrary signed sums are rewritten as sums of pure tensors. The transfer
  (ar) tensor b=a tensor (rb) uses r in the ring under the tensor; in the
  Q tensor_Z Q example only INTEGER transfers are permitted.
- Stable labels shared with author 20 remain: `lec19:tensor-definition`
  (additive generation by pure tensors), `lec19:balanced-map`,
  `lec19:universal-property`, `lec19:induced-map`, `lec19:composition`,
  `lec19:q-tensor-q-map`, `lec19:q-tensor-q-kernel`,
  `lec19:right-exactness`. New supporting labels are
  `lec19:right-exact-balanced` and `lec19:right-exact-first-factor`.

## Baseline question disposition

| Issue | Source evidence and editorial resolution | Verification / frames |
| --- | --- | --- |
| L19-Q01 | p. 12 opening says id tensor f, but the theorem has right input modules and tensors A tensor_R D, and its calculation uses (h tensor id)(f tensor id). Use f tensor id_D throughout, with h:B→A a RIGHT-linear retraction and _R D left. | The map A tensor_R D→B tensor_R D has f in the FIRST factor; its retraction is h tensor id_D. The composition is id on A tensor_R D by hf=id_A. `split-exactness`, `split-exactness-proof`. |

This is a typed mathematical editorial resolution, not a user reply or a claim
about unspoken source intent. The historical question source/PDF remains
unchanged in the reference edition. No active pending-confirmation notice or
AMBIGUITY marker remains in the teaching lecture.

## Editorial decisions

Frame names abbreviate `lec19:`.

| ID | Source issue / page | Edited construction or essential argument | Verification | Frames |
| --- | --- | --- | --- | --- |
| L19-E01 | p. 1 free group notation can conflate pairs with their addition. | F=Z^(A×B), formal basis symbols e_(a,b), unique finite-support coefficients. Announce right/left inputs and additive output. | Direct-sum construction; formal symbols have no pair-addition relation yet. | `free-pairs` |
| L19-E02 | p. 1 relation subgroup. | Three families explicitly generate a subgroup by finite INTEGER combinations; explain the two module actions in the balance relation. | No undeclared R-action on the free abelian group. | `relations` |
| L19-E03 | pp. 1–2 quotient and general sums. | Define F/Y, pure tensor, additive generation and nonunique expression; no additional ring action claimed. | Quotient of an abelian group, generated by images of the basis. | `tensor-definition` |
| L19-E04 | p. 2 identities and mismatched proof numbering. | State all three defining identities, evaluate the second-variable quotient relation, and identify the other two proofs with their relation families. | Exactly the three generators killed by Y. | `elementary-identities`, `additivity-proof` (same frame) |
| L19-E05 | pp. 2–3 only natural multiples proved, later signed sums suppressed. | Establish zero in both factors, negatives and all n∈Z, then absorb every signed integer coefficient into its first factor. Zero factor and empty sum covered. | Additive cancellation, repeated addition and inverse; no arbitrary scalar extension. | `multiples-zero-proof` |
| L19-E06 | p. 3 balanced definition. | Biadditivity plus R-balance into an abelian group, with no action on target. Define natural balanced tau. | Matches all quotient relations. | `balanced-map` |
| L19-E07 | p. 3 universal triangle. | State unique GROUP homomorphism f*, editable triangle; explicitly distinguish balanced set maps tau/f from f*. | Commutativity is f* tau=f, not an assertion that tau is a group homomorphism on the product. | `universal-property` |
| L19-E08 | p. 4 free extension and relation vanishing. | Define f-bar by unique finite coefficients; prove additivity and explicitly kill each relation family, hence all of Y. | Finite support and integer linearity. | `universal-extension`, `universal-relations` (same frame) |
| L19-E09 | pp. 4–5 quotient and uniqueness. | f*(z+Y)=f-bar(z), verify representative independence, group linearity and equality on all generators for uniqueness; editable quotient triangle. | Differences in Y lie in the kernel. | `universal-quotient-uniqueness` |
| L19-E10 | p. 5 Z tensor Q example. | Verify multiplication balance over Z; use s(q)=1 tensor q and both inverse identities instead of an equivalent kernel sum. | Integer m transfers from 1 tensor mq to m tensor q; equality extends from pure generators. | `z-tensor-q-map`, `z-tensor-q-kernel` (same frame) |
| L19-E11 | p. 6 Q tensor Q example can tempt rational balance. | State tensor_Z and multiplication map, verify balance only for integers, prove surjectivity. | Target is additive Q, not an assumed Q-linear tensor. | `q-tensor-q-map` |
| L19-E12 | p. 6 denominator calculation. | Display p/q tensor m/n = (p/(qn) n) tensor m/n = p/(qn) tensor m = pm/(qn) tensor 1; then explicit inverse s(a)=a tensor 1. | Both transferred scalars n,m are integers; q,n≠0 and signed values allowed. | `q-tensor-q-kernel` |
| L19-E13 | pp. 6–7 induced map theorem. | f right-linear, g left-linear, f tensor g group homomorphism; editable natural square. | Pure-image function h is typed into A' tensor_R B'. | `induced-map` |
| L19-E14 | p. 7 induced-map proof. | Show both additive checks and the complete balance chain f(ar)=f(a)r, g(rb)=rg(b), then universal property. | All action sides fixed; no target R-action is used. | `induced-map-proof`, `induced-map-balance` (same frame) |
| L19-E15 | pp. 7–8 composition. | Evaluate composition on pure generators, also establish tensor identities and zero maps needed later. | fg=f∘g order respected; additively generating pure tensors suffice. | `composition` |
| L19-E16 | p. 8 cyclic tensor Q zero. | n≥1, q≠0, divide the rational factor by n and transfer integer n to the finite cyclic factor. n=1 covered. | Denominator nq≠0, every pure generator zero. | `zn-tensor-q` |
| L19-E17 | p. 8 coprime orders. | m,n≥1; Bezout with possibly signed r,s; use ma=0 and nb=0 on the correct factors. | All signed identities proved earlier. | `coprime-cyclic` |
| L19-E18 | p. 8 unsolved examples. | Retain Prüfer tensor Q and gcd cyclic tensors as exercises, with p prime and orders positive. | Internally verified below; no solutions added to slides. | `tensor-exercises` |
| L19-E19 | p. 9 right exactness. | Explicit left-module sequence, right D, output groups; abbreviate u=id_D tensor f, v=id_D tensor g. | No initial zero/injectivity asserted. | `right-exactness` |
| L19-E20 | p. 9 initial proof. | Lift each finite pure-sum component for surjectivity, then use composition/zero identities for Im u⊆ker v. | General signed sums were normalized earlier. | `right-exact-surjective`, `right-exact-inclusion` (same frame) |
| L19-E21 | p. 10 quotient. | H=Im u, T=(D tensor B)/H, v-bar(z+H)=v(z), verify representative independence; diagram records v=v-bar q. | H⊆ker v is exactly the required condition. | `right-exact-quotient` |
| L19-E22 | p. 10 lift independence. | h(d,c)=d tensor b+H for g(b)=c; two lifts differ by f(a), hence tensor difference is u(d tensor a)∈H. | Explicit image membership, not a mere assertion of zero difference. | `right-exact-well-defined` |
| L19-E23 | p. 10 balance why-prompts. | Supply BOTH additive variables and R-balance using the chosen lifts b,b_1+b_2,rb. | Independence just proved permits these convenient choices. | `right-exact-balanced` |
| L19-E24 | pp. 10–11 inverse. | Construct h* by universal property; check h* v-bar=id_T and v-bar h*=id on their actual pure/quotient generators. | Both groups generated as stated, so the full identities follow. | `right-exact-left-inverse` |
| L19-E25 | p. 11 kernel equality and other tensor order. | Deduce z∈ker v⇒q(z)=0⇒z∈H. For a right-module sequence, give the lift h'(c,d)=b tensor d+H', representative difference and explicit balance using g(br)=cr. | Completes the orientation required by split preservation without interchanging factors. | `right-exact-conclusion` (alias on inverse frame), `right-exact-first-factor` |
| L19-E26 | p. 11 split theorem. | State RIGHT input sequence, LEFT D, additive output; use right exactness plus the actual retraction. | Splitting lemma of 16 applies to right modules and to abelian output groups. | `split-exactness` |
| L19-E27 | p. 12 inconsistent opening order. | Correct to f tensor id_D; editable retraction diagram and (h tensor id)(f tensor id)=id. | Gives injectivity and a retraction, so the output short sequence splits. Q01 resolved. | `split-exactness-proof` |
| L19-E28 | p. 12 finite direct sums. | Preserve abelian-group/Z scope; canonical two-summand split sequence, finite induction and n=0 zero case. | Particular canonical injection/projection carry through tensor maps. | `finite-direct-sum` |
| L19-E29 | p. 12 direct-sum consequence. | Give coordinate Phi from pi_i tensor id and inverse from i_i tensor id; diagram and projection/injection identities justify both composites. | Finite product equals direct sum, so the coordinate tuple is a group map to T. | `finite-direct-sum-proof` |

## Reconstructed author mathematics and boundary checks

1. **Free quotient.** Formal e_(a,b) are basis symbols, not the actual elements
   of A×B being added inside F. This prevents imposing the desired relations
   before the quotient. A finite-support integer family gives the unique free
   extension. Killing all three relation families kills their full subgroup.
   Coset differences then prove well-definedness of f*. Equality on pure
   generators proves uniqueness without assuming all tensors are pure.
2. **Signs and zeros.** Zero tensors follow from cancellation. Negative-factor
   identities follow by adding a and −a; repeated addition covers positive
   integers, and signs cover negative ones. Thus every signed finite sum may
   be rewritten with coefficient 1 before the surjectivity argument. With a
   zero factor every generator vanishes. At the zero ring, unital A=B=0;
   F has the formal symbol e_(0,0), but Y kills it, so the construction still
   gives zero rather than mistakenly treating the pair set as empty.
3. **Rational examples.** Multiplication is additive and Z-balanced. In Z
   tensor Q, moving an integer m gives s mu(m tensor q)=m tensor q. In Q
   tensor_Z Q, denominators q,n may be negative but are nonzero; the two
   transfers use n and m in Z. No rational scalar is transferred. The pure
   identity gives both inverse identities, hence the full group isomorphism.
   This reproduces the source kernel calculation's actual mechanism.
4. **Induced maps.** Both additivity identities and the scalar chain were
   checked directly. The right action f(ar)=f(a)r and left g(rb)=rg(b)
   are essential. Composition is evaluated in the declared order. Identity
   and zero maps follow on pure generators; these justify vu=0 and the
   split retraction rather than presupposing a functor theorem.
5. **Examples/exercises.** n≥1 makes division by n legitimate in cyclic
   tensor Q, including the trivial group at n=1. Bezout r,s can be negative,
   which is why the earlier extension to all integers matters. Internally,
   the Prüfer exercise is valid: each element has finite p-power order,
   while Q is divisible by that order, so each pure tensor vanishes. For
   the gcd exercise, the tensor is generated by e=1 tensor 1; m,n kill it,
   hence d kills it. The balanced multiplication mod d induces the inverse
   to Z_d→tensor, 1↦e. These checks verify the exercises WITHOUT displaying
   their solutions in the deck.
6. **Right exactness.** Only finitely many lifts are selected for any sum.
   H is an additive subgroup, sufficient for its quotient; no R-action on
   D tensor B is invoked. Two lifts b,b' differ by f(a), explicitly putting
   their tensor difference in H. For fixed d,d', the same lift b proves
   first-variable additivity; b_1+b_2 proves second-variable additivity;
   rb is a lift of rc and proves balance. Both inverse identities are on
   the correct generating sets. Finally z∈ker v gives v-bar(qz)=0, hence
   qz=0, giving ker v⊆H. The right-module version uses br as a lift of cr
   and checks h'(cr,d)=h'(c,rd), with no factor interchange. All-zero
   modules and H=0 or the whole group satisfy the same argument.
7. **Split preservation.** A right-linear h:B→A with hf=id_A is a retraction
   for the actual f. The induced h tensor id_D retracts f tensor id_D,
   proving both injectivity and a left inverse. Right exactness supplies
   the remaining exactness before the Z-module splitting lemma is applied.
   An arbitrary external isomorphism of middle groups is not used.
8. **Finite direct sum.** The source's two-summand split row gives the
   required result by finite induction. For the actual coordinate map,
   Phi=(pi_i tensor id)_i lands in the finite direct sum, and the inverse
   Psi is defined by its component maps i_i tensor id. On a source pure
   generator, Psi Phi is sum_i i_i(a_i) tensor b=(a_i) tensor b. On each
   target component, Phi Psi is identity by pi_i i_j=delta_ij. n=0 gives
   zero on both sides. No infinite-family distribution is claimed here.

## Actually inspected verification references

**R1.** Romyar Sharifi, UCLA, [Abstract Algebra, Chapter 8](https://www.math.ucla.edu/~sharifi/notes/algebra-ch08.html),
Definition 8.4.1, Remark 8.4.3, and Proposition 8.4.9 with proof, inspected
2026-10-27. These check the free-abelian quotient, pure generation and universal
property; for the last result the base ring is Z and the possibly
noncommutative algebra is our R. Only these locators are used. The intervening
extra scalar-action argument and later associativity/algebra material are not
imported; no undeclared action on a free abelian group is assumed.

**R2.** Sharifi, [Abstract Algebra, Chapter 12](https://www.math.ucla.edu/~sharifi/notes/algebra-ch12.html),
Lemma 12.5.8 and its complete proof, inspected 2026-10-27. This verifies the
additive-group right-exactness statement and quotient/lift inverse. The
proof's brief balance assertion is expanded into all three checks here.
No categorical adjunction or derived-functor theorem is used.

No failed fetch, uninspected page or search-only result is claimed as evidence.
The proofs above were reconstructed independently rather than accepted solely
on the authority of a reference.

## Editable diagrams and design

Six editable TikZ/TikZ-CD diagrams in LTR contexts:

1. `universal-property`: balanced set maps tau,f and the unique GROUP map f*.
2. `universal-quotient-uniqueness`: group quotient q:F→F/Y, free extension
   f-bar and the factor f*, with q correctly marked surjective.
3. `induced-map`: natural square for f×g, tau/tau' and f tensor g.
   Commutativity is equality of the displayed pure images; tau/tau' are
   not asserted to be group maps on the product.
4. `right-exact-quotient`: q, v and v-bar, with q and v surjective as
   already proved; v-bar's invertibility is proved on subsequent frames.
5. `split-exactness-proof`: f tensor id_D and its reverse retraction
   h tensor id_D, correctly typed on A tensor D and B tensor D.
6. `finite-direct-sum-proof`: coordinate projection triangle
   p_i Phi=pi_i tensor id_B, with the indicated source and target sums.

No diagram substitutes for a missing balance or inverse argument. All arrow
types and identities were checked. Related proof fragments were merged where
they fit, and lift independence/balance were separated for legibility. No tiny
font or shrink is used; Persian style and normal-direction math are retained.

### Source coverage: primary

| PDF page | Teaching frames (prefix lec19:) | Complete source accounting | Decisions |
| --- | --- | --- | --- |
| 1 | `free-pairs`, `relations`, `tensor-definition` | Formal free abelian group, all three relations, quotient definition. | E01–E03 |
| 2 | `tensor-definition`, `elementary-identities` / `additivity-proof`, `multiples-zero-proof` | General finite signed sums, all five identities, quotient computation; integer extension added. | E03–E05 |
| 3 | `multiples-zero-proof`, `balanced-map`, `universal-property` | Zero/multiple calculations, balanced definition and universal triangle. | E05–E07 |
| 4 | `universal-extension` / `universal-relations`, `universal-quotient-uniqueness` | Free extension, all relation families killed, quotient homomorphism and representative independence. | E08–E09 |
| 5 | `universal-quotient-uniqueness`, `z-tensor-q-map` / `z-tensor-q-kernel` | Uniqueness, multiplication example; inverse proof replaces equivalent kernel sum. | E09–E10 |
| 6 | `q-tensor-q-map`, `q-tensor-q-kernel`, `induced-map` | Rational multiplication and exact denominator mechanism, induced-map statement with sides explicit. | E11–E13 |
| 7 | `induced-map-proof` / `induced-map-balance`, `composition` | Both additive checks, balance, universal construction and composition setup. | E14–E15 |
| 8 | `composition`, `zn-tensor-q`, `coprime-cyclic`, `tensor-exercises` | Composition, both zero examples, Prüfer/gcd problems retained as exercises. | E15–E18 |
| 9 | `right-exactness`, `right-exact-surjective` / `right-exact-inclusion` | Theorem, pure-sum lifts, zero composite and image/kernel inclusion. | E19–E20 |
| 10 | `right-exact-quotient`, `right-exact-well-defined`, `right-exact-balanced`, `right-exact-left-inverse` | Quotient factor, lift independence, ALL essential balance checks supplied, induced inverse. | E21–E24 |
| 11 | `right-exact-left-inverse` / `right-exact-conclusion`, `right-exact-first-factor`, `split-exactness` | Both inverse identities and kernel equality; opposite factor order with correctly sided proof, split theorem. | E24–E26 |
| 12 | `split-exactness-proof`, `finite-direct-sum`, `finite-direct-sum-proof` | Typed retraction resolves Q01; source's finite Z-sum split proof retained, coordinate maps completed. | E27–E29 |

## Build, all-page visual self-check and handoff

- Final `make lecture LECTURE=19` passes: 31 PDF pages, 29 active content
  frames. Logs: `build/lecture-19.log`, `build/author19-build.txt`.
  No overfull box, missing character or undefined-control warning is present.
  Existing shared unicode-math/font/bidi diagnostics show no visible defect.
- All source pages and every active mathematical frame were checked against
  the complete proof reconstruction above. All 31 PDF pages were visually
  inspected in numbered sheets; every content page 3–31 was additionally
  inspected individually, including all six diagrams and neighboring proof
  continuations. The final merged inverse/kernel frame and all shifted
  following pages were rechecked after rebuilding. No clipping, overlap,
  broken Persian direction, missing glyph or unreadable label was found.
- Render evidence: `build/visual/lecture19/manifest.json`, `page-01.png`
  through `page-31.png`, `sheet-01.png` through `sheet-06.png`. Stale page 32
  from an earlier author build was removed so the render directory matches
  the manifest.
- There are 29 active frames, 30 exact source comments (including the
  kernel-conclusion group), 29 editorial IDs, 35 unique stable labels,
  and six diagrams. All baseline labels are retained; merged frames keep
  aliases. No active approval-dependent wording remains.
- Exact fingerprints at the top bind this final author draft. Author slide
  edits are paused during the separate final review. Shared files and the
  original reference edition were not edited.

## Author checklist

- [x] All 12 handwritten pages, frozen ledger and Q01 accounted for.
- [x] Source scope and intended exercise boundaries preserved.
- [x] Free construction, all balances, lift independence and inverse identities checked.
- [x] Right/left module sides, tensor order, signs and zero/empty cases checked.
- [x] Q01 resolved editorially with a typed retraction calculation.
- [x] Six editable diagrams and all 31 rendered pages inspected.
- [x] Stable exact fingerprints handed to separate final reviewer.
- [x] Independent final approval recorded; no correction was required.

No mathematical limitation remains identified. `/root/reviewer` independently
approved the exact stable draft on 2026-10-28 without a correction. Approved
slides/PDF remain frozen; the coordinator handles final export.

### Independent final approval (2026-10-28)

`docs/reviews/19.md` approves the exact section/PDF/configuration fingerprints
above. The separate reviewer `/root/reviewer` read all 12 actual source pages
and Q01, reconstructed every critical proof and challenge case, and inspected
all six diagram types and every rendered page 1–31 individually at 125 dpi.
No mathematical or visual correction was required. This update changes only
editorial status/checklist/approval metadata; approved source/PDF bytes remain
unchanged.
