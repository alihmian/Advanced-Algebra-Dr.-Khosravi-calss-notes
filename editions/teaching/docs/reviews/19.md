# Independent final review: lecture 19

- Status: `approved`
- Reviewer agent: `/root/reviewer`
- Author: `/root/author04` (different agent).
- Review date: 2026-10-28.
- Section SHA-256: `a30205316e21afc2c9754348e5e80bbe9ba9d0feef5622e8c28d27d47cd9a7cc`
- PDF SHA-256: `ef473ee17a4d71563b7c8a7bee5bfb272c79e6b6bea115aacc492518283d553c`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Preview: `build/lecture-19.pdf`, 31 PDF pages / 29 content frames.
- Log: `build/lecture-19.log`.
- Independent render evidence: `build/visual/review19/manifest.json`, 125 dpi.

Approval binds exactly these source, PDF and common-configuration bytes. The
three fingerprints were recomputed with `edition_status.py 19 --fingerprint`
after the completed review; the independent render manifest's PDF hash agrees.
The reviewer did not edit the slide source or rebuild the author's PDF.

## Scope and source verification

Read all 12 actual source images individually:
`build/source-pages/lecture-19/primary/page-01.png` through `page-12.png`.
Immutable source: `../../sources/lectures/19 Tensor product .pdf`, SHA-256
`6c8d8eb0a654e5fd438815c3f0661c9a00f5157c02fa284ad88bcf3e3babdaba`.
Manifest: `../../sources/manifest.json`, SHA-256
`4f5efe807bc12b8c3b4fe5f7f3258c5724639049808a35a06b9e535f07228f47`.
Read the full frozen ledger and Q01 project at baseline
`5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`, the complete active section and
`docs/editorial/19.md`. Inactive original section reconstructs byte-equal to
baseline. All source items are accounted for in the editorial page table:

- pp1–4: free abelian construction, relations, signed pure generation,
  balanced maps and existence of the universal map.
- pp5–8: uniqueness, both rational isomorphisms, induced maps and composition,
  the cyclic/coprime zero examples and both unsolved source problems.
- pp9–12: right exactness, quotient/lift proof, opposite factor order,
  split preservation, finite direct-sum distribution with its canonical maps.

The rational tensor example on p6 has a supplied proof and is correctly taught
as an example. Prüfer and gcd questions on p8 remain exercises. Completing the
p10 balance prompts is necessary to establish the taught exactness theorem and
is correctly identified as editorial work. The final direct-sum result retains
the actual p12 finite abelian-group/Z scope.

Q01 is correctly resolved: f acts in the FIRST tensor factor, with right-linear
h:B→A retracting f, so h tensor id_D retracts f tensor id_D. Replacing this by
id tensor f would change the domains and is not valid in the displayed sequence.
This is an independently justified correction, not a purported user answer.

## Independent mathematical reconstruction and challenge checks

1. **Construction and universal property.** Formal basis symbols in
   Z^(A×B) have unique finite integer coefficients before the quotient. The
   three relation families generate an additive subgroup; no R-module action
   is presumed on this free group or on the resulting tensor. The free
   extension is additive, kills every relation and thus its whole subgroup.
   Coset differences establish well-definedness; pure GENERATORS establish
   uniqueness. I checked the distinction between a sum of pure tensors and
   a single pure tensor. The displayed tau and balanced f are set maps with
   biadditivity, rather than group maps on the product.
2. **Signs and examples.** Cancellation gives zero tensors, negatives and
   signed integer normalization, justifying the later finite-sum lifts.
   The Z tensor Q inverse uses an integer transfer. In Q tensor_Z Q the
   denominator computation transfers only n and m in Z; it never transfers
   a rational scalar through a tensor over Z. Both composites of the proposed
   inverse are identity on generators. Negative nonzero denominators and zero
   numerators cause no exception. The finite cyclic zero example includes
   n=1; the Bezout argument permits negative coefficients. Internally checked
   the two retained exercises: finite p-power order kills each Prüfer pure
   tensor against divisible Q; the gcd tensor is cyclic with generator
   1 tensor1, killed by gcd, and multiplication mod gcd supplies the reverse
   map. These checks do not add solutions to the slides.
3. **Induced maps.** Reconstructed both additive identities and the full
   noncommutative balance chain using f(ar)=f(a)r and g(rb)=rg(b).
   Composition, identity and zero maps agree on the additive pure generators.
   There is no silent interchange of tensor factors or scalar action on the
   target. At the zero ring the input unital modules are zero; the formal
   e_(0,0) is killed by the relations, so the construction still returns zero.
4. **Right exactness.** Surjectivity lifts finitely many summands. The zero
   composite gives Imu⊆kerv. H=Imu is an additive subgroup, sufficient for
   the quotient T. If two lifts of c differ, their tensor difference lies
   explicitly in H. This proves independence before convenient lifts are
   used for BOTH additivities and balance. The universal map and v-bar are
   checked in both composite orders on their actual generating sets. Their
   inverse identities force q(z)=0 for z in kerv, yielding the missing kernel
   inclusion. The right-module version uses br as a lift of cr and checks
   h'(cr,d)=h'(c,rd); it does not use factor symmetry. The theorem carefully
   omits initial injectivity. As a challenge case, tensoring multiplication
   by2 on Z with Z2 makes that map zero, confirming why a general initial
   zero cannot be added.
5. **Split and direct-sum maps.** The actual retraction of f induces the
   correct first-factor retraction. Right exactness supplies the rest of
   the short sequence before the splitting lemma is used. For finite sums,
   coordinate maps land in the stated finite direct sum. Applying the
   proposed inverse after Phi gives sum_i i_i(a_i) tensor b=(a_i) tensor b;
   the other composite follows componentwise from the canonical projection/
   inclusion identities. n=0 returns zero on both sides. No unproved infinite
   direct-sum theorem or lecture20 action/associator is required.

The declared prerequisites occur earlier; no circular dependency was found.
All needed action sides and additive-output categories are explicit.

## References inspected during this review

Read [Sharifi, Chapter8](https://www.math.ucla.edu/~sharifi/notes/algebra-ch08.html),
Definition8.4.1, Remark8.4.3 and Proposition8.4.9 with its proof, using base
ring Z for the additive universal property. Read
[Chapter12](https://www.math.ucla.edu/~sharifi/notes/algebra-ch12.html),
Lemma12.5.8 and its proof, for comparison with the independently reconstructed
quotient/lift argument. The deck supplies the balance and inverse calculations
which that reference compresses. No adjacent scalar-action assertion or later
categorical result was imported into this review's justification.

## All-page visual and diagram review

Individually inspected EVERY rendered PDF page1–31 at125dpi: cover/divider1–2,
all content3–31, including proof continuations and the final boundary.
All text is readable at the shared normal size; no clipping, overlap, missing
glyph, broken Persian direction or illegible equation/arrow label found.
The six diagrams were checked individually on PDF pages9,11,15,23,29,31:

- balanced-map universal triangle: tau/f set-map types and the unique group map;
- quotient triangle: q surjective and f-star q=f-bar;
- induced natural square: correct products, tensors and pure-image equality;
- right-exact quotient triangle: q, v and v-bar correctly typed;
- split retraction: f tensor id_D forward and h tensor id_D backward;
- finite-sum coordinate triangle: p_i Phi=pi_i tensor id_B.

The log contains no overfull box, missing-character or undefined-control
error. Existing shared bidi/font diagnostics were assessed against the actual
render, rather than treated as proof of a defect or ignored without inspection.

## Findings and acceptance

No substantive mathematical, coverage or visual finding remains. No author
correction was required by this independent pass.

- [x] All12 source pages and Q01 independently reconciled.
- [x] Conventions, definitions, hypothesis boundaries and dependencies checked.
- [x] Essential proofs, well-definedness, balances and inverse identities reconstructed.
- [x] All six diagrams checked against the actual maps and categories.
- [x] Every rendered page1–31 individually inspected; readable and unclipped.
- [x] Exact final source/PDF/configuration fingerprints verified.
- [x] Separate author and reviewer; approved for coordinator export.
