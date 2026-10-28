# Independent final review: lecture 20

- Status: `approved`
- Reviewer agent: `/root/reviewer`
- Author: `/root` (different agent).
- Review date: 2026-10-28.
- Section SHA-256: `05580b763d2d3b75bdfbf31a750e347983a71f14aa778ccd14fa44a2424f625e`
- PDF SHA-256: `56b7dca1424a5de5c8a24c83708979f4078e222a39ac165fc41c859b1253a088`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Preview and log: `build/lecture-20.pdf`, `build/lecture-20.log`.
- Reviewed size: 36 active content frames / 38 PDF pages.
- All-page render evidence: `build/visual/lecture20/manifest.json`, 125 dpi.

Approval binds exactly these section, PDF and common-configuration bytes.
The three fingerprints were recomputed after the complete review; the render
manifest binds the reviewed PDF. The reviewer did not edit the slides or
rebuild the author's stable PDF.

## Source scope and preservation

Individually read all THIRTEEN actual handwritten source images:
`build/source-pages/lecture-20/primary/page-01.png` through `page-13.png`.
Immutable original: `../../sources/lectures/20 tensor product 2.pdf`, SHA-256
`21eed06c57c14128c6bb4a0ade5eb88d0cd804de92f390412f8caefa8d5bdae5`.
Manifest: `../../sources/manifest.json`, SHA-256
`4f5efe807bc12b8c3b4fe5f7f3258c5724639049808a35a06b9e535f07228f47`.
Read the complete frozen ledger at baseline
`5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`, full active section and its
inactive historical archive, and `docs/editorial/20.md`. Verified that no
lecture20 question TeX existed at baseline; absence of questions was not
used as evidence of correctness. The complete inactive section reconstructs
byte-for-byte to baseline, with no active TeX escaping its comments. The final
36-frame/38-page count excludes the intermediate stray page recorded by author.

Independently reconciled all source items:

- p1 bimodule definition, two separate matrix actions and incompatibility;
- pp2–4 induced left/right tensor actions, their axioms and induced maps;
- p5 commutative bilinearity and the linear universal property;
- pp6–7 both sided unit isomorphisms and the two rational-base examples;
- p8 loss of initial injectivity and the right-ideal quotient theorem;
- pp9–10 balance, surjection/kernel proof, linear specialization and cyclic gcd;
- pp11–13 iterated-action setup, full two-stage associator and inverse identities.

No source item was omitted. Completing the analogous right-action/unit and
inverse constructions is appropriate essential proof work. The quotient
subgroup clarification corrects a potential sidedness error rather than
silently imposing a stronger hypothesis. The gcd result is a proved corollary
in this source; it remains an exercise in19 without being assumed solved there.
The Q tensor_Z Q prerequisite is the PROVED19 example, independently approved
in `docs/reviews/19.md`, not the Prüfer or gcd exercises. No later result is
used. Source-intent or mathematical limitations are not deferred for replies.

## Independent mathematical reconstruction and challenges

1. **Bimodules and the matrix witness.** Checked the two unital actions and
   required commuting relation. The transpose-twisted right action obeys
   (X dot Z1) dot Z2=Z2^t Z1^t X=(Z1Z2)^t X, so it is genuinely a right
   action. With X=I2,Y=E12,Z=E11, the two mixed products are E12 and0.
   This correctly demonstrates that two module structures need not commute.
   Unitality and both distributivities are also justified.
2. **Induced actions.** For fixed s, alpha_s(a,b)=(sa) tensor b is
   biadditive and R-balanced precisely because s(ar)=(sa)r. Universal
   construction therefore produces an ACTUAL additive map L_s. The module
   axioms are identities of existing group homomorphisms and extend from
   pure generators, including L1=id. The induced f tensor g is S-linear
   because f preserves the left S-action. In the right-hand version,
   beta_s(cr,d)=c tensor r(ds)=c tensor (rd)s uses the other bimodule
   identity. The order (xs)t=x(st), the identity, scalar distributivity and
   induced right-linearity all agree. No unproved action on a raw tensor
   symbol is used to construct itself.
3. **Commutative specialization.** The right action ar=ra is defined only
   under the stated commutativity hypothesis; the displayed order and
   compatibility calculation is correct. Without commutativity that rule
   fails already on a matrix regular module, so the hypothesis is material.
   Biadditivity plus both scalar identities implies balance. The additive
   universal map is then proved R-linear on generators, extending by
   additivity; its uniqueness follows from the additive universal property.
   The product map tau is bilinear, not claimed additive on its product
   group as a single-variable map.
4. **Both units.** Reconstructed balanced multiplication R×B→B, left
   linearity of its induced map and b→1 tensor b, with both composite
   identities. Separately checked the RIGHT-linear map A tensor_R R→A,
   a tensor r↦ar: v(as,r)=a(sr), eta(as)=as tensor1=a tensor s, and both
   inverses preserve the stated side. No scalar factors are commuted.
   The two rational examples correctly distinguish tensor_Z from tensor_Q;
   the first refers to the separately verified19 proof.
5. **Exactness challenge.** Multiplication by2 is injective on Z before
   tensoring; after tensoring with Z2 it kills every pure generator and is
   therefore the zero group map. The unit isomorphism proves its domain is
   nonzero, essential to reject injectivity. Both paths in the square are
   zero after their explicitly defined unit isomorphisms. This contradicts
   no right-exactness claim and does not assert loss of the other exactness
   positions.
6. **Right ideal quotient.** For a mere RIGHT ideal, R/I is a right module
   and IM is the finite-sum ADDITIVE subgroup. Its subtraction closure is
   valid; no left-module quotient is presumed. Recomputed the matrix
   witness I of last-row-zero matrices: it is right-stable, IM=I for M=R,
   but E21E11=E21 lies outside I. Thus the qualification is necessary.
   The map (r+I,m)↦rm+IM is representative-independent and balanced before
   universality is used. The finite-list kernel calculation absorbs each
   r_i into(1+I), substitutes membership in IM, then transfers a_t∈I back
   to the zero coset. This establishes injectivity for arbitrary finite
   sums, rather than only pure tensors. For two-sided I, IM is left-stable
   and R/I is a bimodule; the srm calculation proves left-linearity with
   correct order. The source's commutative case is valid. I=0 gives the
   unit theorem; I=R gives IM=M and zero on both sides.
7. **Cyclic corollary.** m,n≥1, Bezout mZ+nZ=dZ and the third isomorphism
   theorem justify every quotient in the displayed chain. Modulus1 and
   d=1 give zero, without division by a zero modulus. This proof is local
   and does not consume the unsolved19 gcd exercise as a theorem.
8. **Associator.** First checked that B tensor_S C has the displayed left
   R-action and A tensor_R B the right S-action, so both iterated groups
   exist. For fixed c, Tc is biadditive and R-balanced, hence Tbar_c is an
   actual homomorphism independent of inner tensor presentation. Defining
   f(x,c)=Tbar_c(x) secures well-definedness; both additivities and the
   S-balance are verified before obtaining Phi:L→H. Independently rebuilt
   the inverse: fixed-a Ua is biadditive and S-balanced, inducing Ubar_a;
   G(a,y)=Ubar_a(y) is additive in y, additive in a on pure y and hence on
   all y, and R-balanced. For the last extension from generators, both
   G(ar,-) and G(a,r(-)) are existing additive maps, since the induced R
   action is additive. Only then does universality yield Psi:H→L. Both
   composites evaluate to identity on triple pure generators. Inner pure
   generation followed by outer biadditivity proves those triples generate
   the full iterated groups, making both inverse identities valid globally.

Zero modules and zero rings cause no exception: their unital actions force
the relevant zero inputs, the tensor groups are zero and all identities still
hold. The noncommutative arguments require exactly the displayed bimodule
identities; no hidden commutativity, factor swap or unproved multilinear
extension was found. Prerequisites19 and16 precede all uses.

For a primary-source comparison actually inspected during this review, read
[Sharifi, Chapter8](https://www.math.ucla.edu/~sharifi/notes/algebra-ch08.html),
Proposition8.4.18 and its two-stage universal argument, with underlying base
ring Z. This supports the associativity statement; the independent reconstruction
above additionally checks both concrete inverse constructions and identities.
No adjacent assertion replaces any sidedness or well-definedness check here.

## All-page visual and diagram review

Individually inspected EVERY rendered PDF page1–38 at125dpi: cover/divider1–2
and all36 content frames3–38. This includes every continued proof, the dense
right-action/unit and quotient frames, all associator frames30–38 and the final
boundary. Equations, indices, Persian prose and normal mathematical direction
are readable; no clipping, overlap, missing glyph or illegible label found.

Individually checked all four editable LTR diagrams and their path identities:
PDF14 linear universal triangle (bilinear tau/f and unique linear factor);
PDF18 the correctly RIGHT-linear unit map/inverse; PDF22 the zero tensor map
under its two unit isomorphisms; PDF38 Phi and Psi between the actual nested
groups. None of these diagrams falsely assigns an R-action or injectivity to
an additive/zero map. Inverse arrows are justified by the constructed maps.

The log has no overfull-box, missing-character or undefined-control error.
Inherited shared font/bidi diagnostics were assessed against the actual pages
and have no visible counterpart. The existing125dpi manifest matches the
exact reviewed PDF, so no duplicate build or render was necessary.

## Findings and acceptance

No substantive mathematical, source-coverage or visual finding remains.
No author correction was required in this independent pass.

- [x] All13 actual source pages and frozen ledger reconciled; no baseline question project.
- [x] All necessary definitions, action sides, hypotheses and acyclic dependencies checked.
- [x] Essential constructions/balances, quotient kernel and both-stage inverse proofs reconstructed.
- [x] Counterexamples and zero/empty/unit/modulus boundaries challenged.
- [x] All four diagrams and EVERY rendered page1–38 individually inspected.
- [x] Exact final section/PDF/configuration hashes and archive preservation verified.
- [x] Separate author/reviewer; approved for coordinator export.
