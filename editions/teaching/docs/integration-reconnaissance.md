# Course reconnaissance for teaching-edition authors

- Reconnaissance agent: `/root/course_audit`, 2026-10-26.
- Frozen reference: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Evidence inspected: copied slide text for lectures 01-20, frozen original
  ledgers/question descriptions, shared conventions and workflow.
- Scope: triage for authors and integration, **not final mathematical review,
  source-page reconciliation, or rendered-slide approval**. Source images and
  complete item coverage still belong to each lecture's author/reviewer.
- The 01-03 frozen ledgers remain mostly templates: their absence of recorded
  questions is not evidence that their many copied claims were audited.

## Dependency spine

1. **01-03:** groups/rings/quotients, proper prime and maximal ideals, Zorn,
   prime existence and avoidance, commutative radicals/local rings.
2. **04:** general versus unital actions, submodules/quotients, generated and
   cyclic modules, module isomorphism/correspondence, direct sums/products.
3. **05-06:** maximal submodules, simple modules, Zorn complement theorem,
   complemented/semisimple equivalences and finite regular decomposition.
4. **07-08:** additive Hom, commutative scalar Hom, composition, Schur,
   evaluation at one, sum/product universal properties.
5. **09-11:** bases and finite free modules, finite support, chain conditions,
   Prüfer subgroups, finite cogeneration, subquotients/extensions.
6. **12-15:** matrix/End/opposite-ring conventions, Artin-Wedderburn, length
   and Fitting, primitive ideals, radical and Hopkins-Levitzki.
7. **16-18:** radical unit criterion before Nakayama; exactness and splitting
   before projectives/injectives; Baer before divisible iff injective;
   free covers and splitting before the semisimple/projective criterion.
8. **19-20:** balanced maps and tensor universal property before induced maps,
   right exactness/splitting; bimodule actions before associativity.

Do not import lecture 15's radical unit criterion as though it were already
proved in 03: its commutative version is a source exercise there. Lecture 09's
Noetherian aside and free-extension preview anticipate later material; label
them previews or insert only the needed definition, without circular proofs.
Lecture 14's simple-module assertions depend on the unital convention and
maximal-left-ideal existence from 05, not on Hopkins-Levitzki in 15.

## Lecture-by-lecture author priorities

| Lecture | Primary repair and verification risks | Earlier dependencies and baseline issues |
| --- | --- | --- |
| 01 | Replace the false phrase “all abelian subgroups are normal” by subgroups of an abelian **ambient** group. Fix the reversed third ring isomorphism: for `I⊆J`, `(R/I)/(J/I) ≅ R/J`. Reconcile blanket commutativity with matrix-ring examples. Define prime ideals as proper and domains/fields as nonzero. Bound `Z_n` examples; `nZ` is unital when `n=1` (and the zero-ring case requires an explicit convention). The dihedral notation alternates `D_n`/`D_2n`; its distinct-coset argument needs actual normal forms, including `n=2`, not a conjugation contradiction alone. Distinguish maximal in a poset from a maximal ideal, and membership from subset in the Zorn proof. For maximal/spectrum nonemptiness add `R≠0`. Do not infer strict `Max⊊Spec` for every ring; fields give equality. | No substantive baseline questions recorded. All frame labels/source comments still require source establishment. Quotient constructions and Zorn feed 02-05. |
| 02 | For reverse-inclusion Zorn, handle the empty chain separately and prove the intersection of a nonempty chain of primes is prime by comparing an arbitrary chain member with the one omitting `a`. Finish the maximal-to-minimal translation. `Min(I)` should denote a **set**, with `P∈Min(I)`. The exercise must assume `P` prime. Contraction preserves properness using a unital map; extension formula `φ(J)S` needs commutative rings (or two-sided generation). In prime avoidance justify the irredundant-cover reduction by induction and correct the final `P_(k+1)` occurrences to `P_j` for `j≤k`. Keep nilradical claims commutative and remove the malformed apparent equality to all of `R`. | 01 Zorn, prime existence, proper ideals, ring homomorphism convention. No audited baseline question list. |
| 03 | A local ring has one **maximal**, not necessarily one prime ideal. To show every `a∉m` is a unit, use that a nonunit lies in some maximal ideal; `m+(a)=R` alone does not show `a` a unit. State nonzero commutative unital hypotheses for the unit test and the opening unique-prime exercise; the zero ring otherwise satisfies the unit/nilpotent condition vacuously. Make the terse union example explicit: in `F_2×F_2`, the two coordinate ideals already have a nonideal union (one can include the zero ideal as the third ideal); the diagonal additive line is not an ideal. Rebuild the `N(R)=J(R)` equivalence with correct implication arrows and use nonunits = union of maximals. Show units of power series are exactly nonzero-constant series, or retain as an explicit exercise. | 01-02 maximal ideal existence and commutative radical definitions. No audited baseline questions. |
| 04 | Pilot author owns the full action/convention repair. Ensure the default transition is visible, cyclic quotient needs `a∈M`, and sum independence also includes spanning when asserting equality with the ambient module. General actions retain integer summands in generated-submodule formulas. | Q01 unitality; Q02 generator type; Q03 coset evaluation; Q04 spanning/intersection notation. |
| 05 | Resolve properness and prime hypotheses directly. Define “minimal ideal” as minimal **nonzero**, distinguish maximal left from maximal two-sided. Complete the chain-union/disjointness steps of the Zorn complement proof and show the adjoined index is outside the maximal family. Explain finite-length “building blocks” without invoking length before definition as a proved theorem. Complete the essential final rational indecomposability argument; preserve separate intended exercises. | 04 cyclic quotients/correspondence/direct sums; 01 Zorn. Q01 proper ideal, Q02 finite-length context, Q03 prime `p`, Q04 selected index `J`, Q05 proper nonzero rational submodule, Q06 maximal left ideal/commutative scope. |
| 06 | Use a field `F` in `F[x]/(x²)`; show `(x)` and the quotient simple and the extension nonsplit. Correct the submodule theorem to an **isomorphism** to a selected subfamily: a diagonal subspace disproves literal equality. The opening intersection distribution works because `K⊆N`; do not state unrestricted distributivity of the submodule lattice. Make the zero module/empty sum part of semisimple equivalences. In finite regular decomposition specify minimal nonzero **left** ideals and use finite support of `1`; zero ring uses an empty decomposition. | 05 complement theorem and maximal-submodule existence; 04 cyclic classification. Q01 coefficient field; Q02 equality/isomorphism. |
| 07 | Rename End terminology to distinguish endomorphisms from automorphisms; declare `fg=f∘g`. Hom is always an additive group, with pointwise `R` action only for commutative `R`. Repair projection types to `π_i:M_1⊕M_2→M_i`; finish the injectivity and surjectivity arguments. Justify inverses of bijective linear maps in Schur. Evaluation-at-one uses the special noncommutative action `(r·f)(a)=f(ar)`; verify action order, not pointwise multiplication. Infinite sum/product statements must retain the correct product on the Hom side. | 04 sums; 05 simple; 06 semisimple finite decomposition. Q01 projection domain; Q02 second nonzero component. |
| 08 | The second simple-module proof via Hom needs only **additive-group** isomorphisms and nonvanishing; it cannot silently use `R`-linearity of arbitrary Hom spaces. Replace `=` for the Hom decomposition by `≅`. The corollary is finitely many simple **isomorphism types**, not finitely many actual minimal left ideals. Finish both inverse identities in the universal-property converse. State finite support and pointwise interpretation of infinite sums of maps. Empty families give zero sum/product and should remain valid. | 06 semisimple decomposition, 07 Schur/Hom/evaluation. Q01 missing second inverse. |
| 09 | State pairwise distinct basis elements, finite relations, and coefficients in `R`. Bound nonfree `Z_n` examples by `n≥2`; zero module is free. In the rational proof exclude zero basis elements and explicitly cover the empty-basis case. For `(x,y)` explain why no one generator exists (a common divisor of `x,y` is a unit, which would force `(x,y)=R`). Two nonzero elements of a domain ideal are dependent over that domain, using `gf-fg=0`. The Noetherian aside is a preview. | 04 generation; 08 sums; later splitting in 16-17 for the free-extension preview. Q01 distinctness/coefficient ring; Q02 range of `n`. |
| 10 | Complete the coordinate-map proof of finite free `M≅R^n`. Nonzero-ring hypotheses in finite-basis support and invariant basis number need explicit boundary treatment; determinant proof requires commutativity and `1≠0`. Correct Prüfer classification to zero, finite `G_n`, or the whole group, with reduced denominators; prove DCC from it. Use a maximum of **chain indices**, not the number of generators, in Noetherian criterion. Clarify outside-course free-abelian subgroup theorem versus Nielsen-Schreier; neither is proved in current notes. | 09 basis definitions/nonfreeness; 04 chain unions. Q01 nonzero ring, Q02 Prüfer subgroup scope/reduced denominators, Q03 chain index. |
| 11 | For arbitrary-index finite intersections use a minimal finite intersection or choose successive strict reductions; do not enumerate an arbitrary family as a sequence. Correct induced inclusions to weak ones and the descending-proof assumptions to Artinian. Prove the modular identity using containment `N_2⊆N_1`, not unrestricted lattice distributivity. State minimal **nonzero** submodules. Check finite/nonzero summand assumptions and empty sum in chain criteria. Final regular-module theorems use the default unital left convention and cyclic surjections. | 10 chain criteria/finite cogeneration/Prüfer; 09 finite-generation extension; 06 semisimple. Q01 arbitrary intersections; Q02 strictness; Q03 Artinian; Q04 unital left modules. |
| 12 | In noncommutative Hilbert basis theorem announce that `x` is central and all ideals are **left**. Include degree zero in coefficient ideals and degree reduction; verify left closure including cancellation/zero leading coefficient. Define the Hom matrix ring with typed entries `Hom(M_j,M_i)` and multiplication by composition. Preserve order in End of the left regular module: `R^op≅End_R(R)`. Transpose uses entrywise opposite multiplication, not the false ordinary noncommutative transpose identity. Artin-Wedderburn uses additive Hom vanishing and must distinguish grouped internal summands from external copies via `≅`. If division rings are nonzero, zero `R` requires an empty product or a stated nonzero hypothesis. | 07 Schur, 08 sums, 11 chain extension; 06 finite semisimple decomposition. Q01 degree zero/leftness; Q02 Hom structure; Q03 unit. |
| 13 | A general series may contain equal terms; delete repetitions before strict-length/refinement arguments, which otherwise cannot turn zero factors into simple ones. The source's named Jordan-Hölder result proves equal lengths/refinement, not full uniqueness of factor multiset; do not silently claim that stronger theorem. Simple-power corollary needs positive exponents if also concluding `M≅N` (both zero exponents give a counterexample). Finite-length⇔both chain conditions must handle `M=0` separately and select minimal **nonzero** submodules. Complete the exact exponent in Fitting using strict chain length, not eventual stabilization alone. | 11 subquotients/extensions/minimal condition, 07 Hom/Schur. Q01 Fitting bound by `ℓ(M)`. |
| 14 | Require nonzero unital simple rings; otherwise zero ring/nonunital exceptions break the center-field and primitive results. Prove the advertised matrix simple-ring and center-field facts if essential. The outside-course `End_F(V)` example is **not simple** for infinite-dimensional `V`: finite-rank endomorphisms form a nonzero proper two-sided ideal. It is faithful simple on `V` (hence primitive) and nonsemisimple; choose/document the nearest valid source-scope repair rather than repeat the false simplicity. `n≥2` in the proper nonzero left ideal example. Complete equality of element/module annihilators under commutativity. Repair quotient representatives to `r∈R` and `Ann_(R/P)`. | 05 maximal-left-ideal/simple classification, 12 matrix/End conventions, 06 semisimple. Q01 size; Q02 false End example; Q03 types/subscripts. |
| 15 | Announce unital default before broad “every ring” radical statements; reserve the explicit zero-product Prüfer example as nonunital. Use empty intersections/decompositions appropriately at zero ring. Compute or justify `J(M_n(D))=0` before using it in the semisimple criterion; an unresolved exercise cannot silently be a proof dependency. Product radical proof needs maximal-left-ideal classification or an earlier justification. In the unit criterion, if `tx=1` and `ut=1`, then `u=x`, hence `xt=1`; show this essential two-sidedness step. Complete nil-not-nilpotent example's finite-variable exponent bound and a surviving monomial in each power. Keep radical nilpotence proof independent of Nakayama/HL to avoid circularity. A simple Artinian ring's product has a single factor. Lift composition factors with consistent denominator `J^(k+1)M`. | 12 Wedderburn, 14 primitive-annihilator characterization, 13 finite length, 11 chains. Q01 variants (use all A extras with B crosswalk), Q02 quotient powers, Q03 repeated radical subscript. |
| 16 | Normalize Nakayama's two finite indices and show the `k=1` deletion case gives `M=0`. `I` can remain a left ideal because the proof passes to the two-sided radical. State exactness at the middle, not at unspecified endpoints. Repair the short five lemma preimage to `f(m)=n`; check both square identities and every chase. Splitting must give a sequence-compatible decomposition, not merely an arbitrary external module isomorphism. Mark sides of each retraction/section. | 15 radical unit criterion, 04 quotients, 08 sums. Q01 map type; Q02 index. |
| 17 | Free cover must be the external direct sum of copies of `R`, with finite support and evaluation onto all elements; avoid assuming existence of an arbitrary free module without construction. Complete linearity/well-definedness of basis lifts and Baer's larger extension. Correct `theta-tilde(rn)` to `theta-tilde(r)` by its domain. Handle empty chains in Zorn or give an initial extension. The cyclic projective nonfree example is defensibly `Z_6≅Z_2⊕Z_3` with specified quotient scalar actions, and nonfreeness needs a nonzero annihilator argument. The proof that `Hom(Q,Z)=0` uses torsion-freeness to pass from `psi(1)=0` to all rationals. | 16 splitting, 09 free bases, 01 Zorn. Q01 extension formula type; Q02 cyclic ring numeral. |
| 18 | Normalize the divisible group's name and separately extend the zero map for the zero ideal in Baer's criterion. Product injectivity needs componentwise extensions and conversely a direct-summand extension argument. In “every module projective⇒R semisimple”, use the **section of the particular quotient map** to obtain `R=I⊕s(R/I)`; an arbitrary external isomorphism does not establish a complement to the prescribed `I`. Keep projective⇔free over PID as source exercises (the subgroup-free theorem is substantial). | 17 Baer/projectives, 16 splitting, 06 semisimple/complemented. Q01 name, Q02 zero ideal, Q03 compatible splitting. |
| 19 | Keep right/left sides explicit: general tensor product is an abelian group. Extend natural-multiple identities to integers before replacing arbitrary signed sums by sums of pure tensors. Complete the right-exactness inverse's balance and first-variable additivity, and show independence from lifts. Use `f⊗1` in the split sequence with right modules in the first factor. Preserve cyclic/Prüfer source exercises without unsolicited solutions; bound finite cyclic orders. | 08 universal properties, 09 free construction, 16 splitting. Q01 factor order. |
| 20 | Explain that over a commutative ring a left module receives right action `ar=ra` before using bilinearity notation. Specify both unital bimodule actions. For a mere right ideal `I`, `IM` in the quotient theorem is the **additive subgroup** generated by `im`, and `M/IM` only an abelian group; it need not be an R-module. This differs from 15's left-ideal submodule `IM`. In the commutative/two-sided case the module quotient is valid. Verify associativity's induced right `S` and left `R` actions, and the inverse well-definedness (do not argue only on raw pure symbols). | 19 balanced universal property/right exactness, 16 exact sequences. No baseline questions; absence does not remove the quotient-side issue. |

## Small essential arguments useful across lectures

- **Rational indecomposability (05):** any two nonzero subgroups of `Q`
  intersect nontrivially: for nonzero `a/b` and `c/d`, suitable nonzero integer
  multiples give the same nonzero rational (for example `bc(a/b)=ad(c/d)=ac`).
  Thus a direct decomposition of `Q` has a zero summand. This repairs the
  proper/nonzero statement without invoking later injectivity.
- **Missing inverse (08):** if `phi lambda_i=f_i` and `psi f_i=lambda_i`,
  then `(phi psi)f_i=f_i`; uniqueness for the actual direct sum gives
  `phi psi=id` as well as `psi phi=id`. Each uniqueness applies to its own
  domain's universal property.
- **Fitting exponent (13):** a strict chain inside a module of length `n`
  has at most `n` strict steps. Once consecutive kernels (or images) of powers
  agree, all later ones agree. Starting at `ker(f^0)=0` and `Im(f^0)=M`
  therefore gives stabilization by exponent `n`. Use `n=0` with `f^0=id_0`.
- **Noetherian⇒finite generation (10) versus Artinian finite intersections
  (11):** finite supports give a maximum of selected chain indices in the
  first argument; minimality of the set of all finite intersections handles
  arbitrary index sets in the second. These are different finite mechanisms.
- **Tensor right-ideal quotient (20):** the formula remains valid for a right
  ideal precisely because its target is the additive quotient; multiplication
  `(r+I)s` is well-defined on the right, and balance follows from associativity.
  `IM` being stable under **left** multiplication is not available without an
  added ideal hypothesis.

## Cross-course integration gates

- Search all active slides for old pending-user-confirmation wording after
  authors resolve the mathematics. Keep historical markers in comments and
  dispositions in editorial records; do not retain approval-dependent slides.
- Use `End` for all endomorphisms and `Aut` for invertible ones throughout;
  standardize Persian terminology accordingly.
- Keep `Ann_R(m)` left, `Ann_R(M)` two-sided, regular module `{}_R R`, and
  maximal/minimal **left** ideals distinct from two-sided ones.
- Fix the global convention at 01/04 without deleting explicitly taught
  noncommutative and nonunital examples. “Ring unital” must never silently imply
  “arbitrary action unital”.
- Reconcile repeated material: 06's finite semisimple decomposition repeats in
  07; 08's simple-module classification uses the same result; 15's semisimple
  criterion may use 12's Wedderburn but must not depend on 16's Nakayama.
- Review all zero-object, empty-family and nonzero-ring cases, especially 01-03
  existence/local rings, 09-10 bases, 12 Wedderburn, 13 exponents/powers,
  14 simple/primitive, and 15 finite intersections.
- Every arrow in proof diagrams should display its actual module side and
  source/target; Hom decompositions are additive isomorphisms unless a valid
  scalar structure was explicitly introduced.

No lecture status or final-review record was changed by this reconnaissance.
