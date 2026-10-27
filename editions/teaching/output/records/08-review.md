# Independent final review: lecture08

- Status: `approved`
- Reviewer agent: `/root`
- Author agent: `/root/course_audit` (different from reviewer).
- Review date: 2026-10-27.
- Baseline commit: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Section SHA-256: `ece40d57ec67b853e62c5d534ad17429cdec354e902cd86a17b08d9009063876`
- PDF SHA-256: `a1259cc4a5e77f57808b750269a7cc3d16b52aaf8d6555f103736377c5eec95a`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Preview: `build/lecture-08.pdf`; log: `build/lecture-08.log`.
- Render evidence: `build/visual/author08/manifest.json`, all15 PDF pages.
- Immutable source: `sources/lectures/08  direct sum.pdf`, `primary`, SHA-256
  `796cc3bffb70c79d82af73325e1948c2ee227e461146e11df85fd9b81e1c4e0d`.

## Independence, scope and evidence

The coordinator did not author this lecture. Final review ownership was
explicitly transferred from `/root/reviewer` to `/root` before that reviewer
started08. This is the single separate final review, not an extra review or
self-approval. Author slides remained paused throughout. I read all active
TeX, editorial decisions and the complete frozen original lecture ledger and
Q01 ambiguity record, including its historical user reply. I independently
visually inspected all six actual handwritten images (p6 blank), compared their
items with the active teaching scope, and individually inspected every final
PDF page1-15 at the existing125dpi render resolution. The five diagram pages
7,12-15 were examined individually with their code and stated identities.
Final hashes match the stable handoff and were rechecked after inspection.

## Independent reconstruction of the mathematics

1. **Simple module as a minimal left ideal.** For M simple, the earlier cyclic
   classification gives M≅R/I with I maximal left. The regular semisimple
   module supplies an actual complement I′. I reconstructed q restricted to
   I′: every coset has an I′ representative by R=I⊕I′, its kernel is zero by
   intersection, and it is left-linear. Thus I′ is nonzero and simple. The
   result is about left ideals; no quotient-ring structure of R/I is used.
2. **Second proof by Hom.** The finite restriction map sends f to its maps on
   the I_i; its inverse is the finite sum Σg_iπ_i. Restricting the latter to
   I_j yields g_j, and finite-coordinate reconstruction yields the other
   inverse identity. Both maps are additive; arbitrary Hom_R(I_i,M) is not
   assumed an R-module. Evaluation is used as an additive isomorphism after
   forgetting its special action. A nonzero M forces a nonzero component Hom,
   and Schur applies to the nonzero simple I_i and M.
3. **Finite types.** Every simple M is isomorphic to a member of a fixed
   finite decomposition. This gives at most n isomorphism classes, permitting
   repetitions among I_i. It does not count all actual minimal left ideals.
4. **Sum construction.** Canonical inclusions/projections are typed correctly;
   π_iι_j=0 for i≠j and π_iι_i=id. Every tuple has finite support. I checked
   the constructed φ(m)=Σf_i(m_i) on a common finite support of two elements,
   then checked scalar multiplication without commuting r past any element
   of R. Multiplication may shrink support; extending the sum by zero terms
   makes the displayed equality valid. The infinite map-sum shorthand is
   explicitly pointwise, not an unsupported infinite group sum.
5. **Commutation and uniqueness.** Evaluating φι_j on an arbitrary a∈M_j
   kills every nonmatching coordinate. Any competing map has the same value
   on the finite expansion of every tuple, proving uniqueness. Transport
   along h:S→M gives λ_i=hι_i and φ_M=φh^-1 with the same quantified property.
6. **Converse and Q01.** From M's hypothesized universal property construct
   φ:M→S with φλ_i=ι_i; from actual S construct ψ:S→M with ψι_i=λ_i. The
   equality (ψφ)λ_i=λ_i proves ψφ=id_M by uniqueness for M. Independently,
   (φψ)ι_i=ι_i proves φψ=id_S by uniqueness for S. Each uniqueness argument
   has the correct domain, target and family. Neither identity is inferred
   merely from the other. This is a valid editorial proof completion and
   does not purport to be a user answer to the old question.
7. **Product exercise.** I independently checked validity: coordinate maps
   assemble to x↦(f_i(x)) in the actual product, which is linear and unique.
   The converse follows by two opposite universal maps and the two separate
   uniqueness arguments. The slides preserve this as an exercise instead of
   supplying an unnecessary solution.

## Hypothesis and counterexample challenges

- For R=M_2(Q), arbitrary pointwise r f need not be R-linear. The repaired
  second proof uses additive maps only and survives this noncommutative test.
- M_2(Q) has infinitely many actual minimal left ideals (one for each fixed
  one-dimensional row space), while its regular module has a finite simple
  decomposition. The isomorphism-type conclusion is exactly the valid one.
- Hom_Z(Z/2,Z/3)=0 although neither module is zero, because a value killed by2
  in Z/3 is zero. Thus the preserved converse question is a real exercise,
  not an implicitly asserted false result.
- A one-sided inverse alone is insufficient: inclusion of the first summand
  and projection in X⊕X give a left-inverse pair whose other composition is a
  proper projection when X≠0. Both identities in the repaired argument are
  indispensable and now separately proved.
- Empty index family gives actual sum/product0. In the sum converse, uniqueness
  for M forces id_M=0 as both it and zero satisfy the empty family; the proof
  remains valid. Zero summands cause no issue. For the zero ring, there is no
  nonzero unital simple module and the representative list is empty, so the
  simple-module assertion is vacuous, not an invalid n=0 Schur argument.

These challenges are independent algebraic checks. No uninspected external
reference is claimed as review evidence; I did not assume that an author-cited
reference alone establishes the argument.

## Diagrams and all-page visual review

| PDF page / frame | Typed path / visual check |
| --- | --- |
| 7 direct-sum-universal-property | M_i→M→X equals f_i:M_i→X; dashed arrow has the correct outgoing direction and uniqueness quantifier. |
| 12 reverse-construction | φ:M→S, ψ:S→M; opposite dashed arrows and both defining triangles are legible and match the two distinct constructions. |
| 13 reverse-inverse-M | λ_i followed by ψφ equals λ_i into M; shortcut and long path share endpoints. |
| 14 reverse-inverse-S | ι_i followed by φψ equals ι_i into S; separate identity uses S's property. |
| 15 product-universal-property | X→M→M_i equals f_i:X→M_i; incoming universal arrow correctly reverses the sum pattern. |

All15 pages, including cover/divider, were individually inspected. Normal text,
Persian direction, mixed notation, finite-support indices, equations and
arrowheads are readable. No clipped content, label collision, overflow or
missing glyph found. The construction/verification split gives the converse
space to explain why two identities are needed. The source's exercises remain
visible and are not replaced by unrelated material. The log has no overfull,
missing-character, undefined-control or fatal warning; inherited theme bidi
and cover-underfull diagnostics show no visible defect here.

## Findings and acceptance

| Priority | Finding | Required correction | Status |
| --- | --- | --- | --- |
| None | No substantive mathematical, coverage or visual defect found. | None. | Exact final hashes confirmed unchanged. |

- [x] All six source pages and Q01 disposition checked.
- [x] Prerequisites, local hypotheses, left/right and additive structures checked.
- [x] Critical proofs reconstructed; boundary cases and counterexamples tested.
- [x] All five editable diagrams and identities checked.
- [x] All15 rendered PDF pages individually inspected.
- [x] Distinct author/reviewer identities and exact fingerprints recorded.
- [x] No substantive unresolved finding or unverified limitation.

Conclusion: **approved** for this exact draft/configuration. Coordinator may
export the reviewed PDF and records. Later substantive changes reopen review.
