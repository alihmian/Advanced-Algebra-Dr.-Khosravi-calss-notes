# Independent final review: lecture 15

- Status: `approved`
- Reviewer agent: `/root`
- Author agent: `/root/course_audit` (different from reviewer).
- Review date: 2026-10-27.
- Section SHA-256: `718c0c38890f4ee877cdf07b389733e4a9d79d427023fd6ddd489a32ec8954b8`
- PDF SHA-256: `6569a359b0ae113b868b36933f0d4e2f1b5feb220c95e41c3d0b90023d8e5e82`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Source A: `sources/lectures/15 Jacobson Radical.pdf`, unresolved-a, all 16 actual pages; SHA-256 `a0a2b9ef216a8e8332c2186abc7b6d47ea3216e21c9cd6d7d79eb6df51d6504b`.
- Source B: `sources/lectures/15 Jacobson Radical_241111_015647.pdf`, unresolved-b, all 13 actual pages; SHA-256 `bc5501c6c90cff1afae1b5376aeb2010b270a9f9f62f70e419c5a2f9bad61646`.
- Preview/log: `build/lecture-15.pdf`, `build/lecture-15.log`.
- Render evidence: `build/visual/author15/manifest.json`; all 42 pages checked in 11 sheets, diagrams/critical pages 6, 10, 15, 21, 22, 30 and 36 individually; corrected page 40 and neighbors 39/41 independently reinspected after the final build.

## Independent scope and variant reconciliation

I read the complete frozen ledger and three-question TeX source, all 29 actual
handwritten images at 150 dpi, every active frame and the editorial record.
Both variants were compared page by page through B's ending. B1-12 repeats
A's mathematics. A2 has the extra red quotient-module/ring caution, A10 extra
nil/nilpotent emphasis, and A11 notation annotation; these are retained with
correct provenance. B13 ends after the Hopkins–Levitzki statement. The A13
continuation and A14-16 contain its proof and ensuing consequences. No B-only
result or contradictory replacement was found. Retaining all A material in
its order accounts for the supplied scope without pretending that a user
selected an authoritative original. Q01 is thus resolved editorially.

Q02 is repaired by a common denominator B=J^(k+1)M and zero B/B, with the
induced factor isomorphism actually proved. Q03's repeated radical exercise
is stated for both sides: the needed left matrix calculation is proved
before use, and the right result follows from the later general equality.
All 40 frames have source comments, matching editorial IDs and unique labels;
all baseline labels survive. The archived draft reconstructs byte for byte
to the frozen input. No active deferred proof or provisional claim remains.

## Reconstructed mathematics and counterchecks

- Main radical statements use unital rings/unital left modules, with the
  zero ring allowed and empty intersections equal to R. Nonzero R has proper
  maximal left ideals. IM is a submodule for a LEFT ideal by additive closure
  and r(am)=(ra)m. R/L is correctly a left module when L is merely left;
  no quotient-ring action is silently assumed.
- For a primitive annihilator P=Ann(S), every nonzero x in simple S gives
  the onto linear map r↦rx with kernel Ann(x), so Ann(x) is maximal left.
  Their intersection is exactly Ann(S). Conversely Ann(R/L)⊆L follows by
  applying the annihilator to 1+L. These two mechanisms prove both
  containments in J_l=intersection of primitive ideals=intersection of all
  simple-module annihilators. Module annihilators are two-sided, so J_l is
  two-sided before any unit or nilpotence argument. The commutative
  Ann(x)=Ann(S) calculation explicitly uses ar=ra.
- In M_n(D), D nonzero division and n≥1, the column module is simple:
  choose nonzero x_j and put B_ij=y_i x_j^−1, other columns zero. Then
  Bx=y with correct noncommutative order. Testing standard columns proves
  faithfulness. The annihilator description therefore gives J_l=0 before
  its use in the semisimple criterion; an unresolved exercise is not being
  treated as a theorem.
- Finite intersection uses the DCC minimal element among ALL finite
  intersections including R, then intersects it with an arbitrary further
  maximal left ideal. It does not enumerate a possibly uncountable family.
  In A×B, multiplication by (1,0),(0,1) splits every left ideal. A maximal
  one has precisely one full factor and one maximal factor. Intersection
  gives J_l(A×B)=J_l(A)×J_l(B), with zero/empty products checked. Ring
  isomorphisms preserve that classification. Thus the approved Wedderburn
  theorem plus the preceding matrix calculation gives the forward radical
  criterion without circularity.
- For the converse, the diagonal R→⊕R/L_i is left-linear with kernel their
  zero intersection. Its image is a submodule of a finite semisimple sum,
  hence semisimple by the approved earlier result. R=0 is handled separately.
  For simple Artinian R, the proper two-sided radical is zero. More than one
  nonzero Wedderburn factor would give a nonzero proper two-sided ideal;
  the conclusion is correctly a SINGLE matrix ring.
- Maximal-left-ideal correspondence proves J_l(R/J_l)=0 by preimages of
  intersections, including zero. Artinian quotient inheritance gives the
  semisimple radical quotient. In the commutative finite-maximal theorem,
  the descending PRODUCT chain stabilizes; containment in the next prime
  maximal forces one earlier ideal to lie in it. The explicit choices of
  elements outside the prime justify that finite-product inference.
- The left-inverse criterion proves properness of R(1−ra) when no left
  inverse exists. A containing maximal ideal would contain both 1−ra and
  ra, a contradiction. The implication to killing all simple modules
  uses s=ras and an actual left inverse. The reverse uses the proved
  annihilator intersection. The right analogue has the reversed sides.
- The unit criterion's essential one-sided-to-two-sided step is valid:
  x=1−r1 a r2 has tx=1; t=1+c with c=t r1 a r2∈J_l. Thus t has a left
  inverse u, and u=u(tx)=(ut)x=x. Therefore xt=ut=1. No direct-finiteness
  assumption or commutative factor reordering is hidden. Applying this
  criterion in R^op reverses r1,r2; units agree, so J_l=J_r follows.
- Nil versus nilpotent quantifiers are distinct. In the polynomial example,
  each zero-constant representative using x1,...,xm has f^N∈I for
  N=1+Σ_i i: every monomial has some exponent ≥i+1. For every n,
  x_n^n lies in the n-th ideal power and survives modulo the monomial ideal
  by monomial independence. This proves both claims, without a uniform
  nil exponent. Geometric sums give the correctly sided inverse for every
  nil one-sided ideal, proving its inclusion in the common radical.
- Radical nilpotence is independently proved BEFORE Nakayama/HL. After
  J^k=J^(k+1) stabilizes, the family of left ideals L with J^kL nonzero
  contains J. Choose a member L0 minimal IN THAT FAMILY. A suitable
  a∈L0 has J^ka nonzero. Ja is a left ideal contained in L0 and
  J^k(Ja)=J^(k+1)a=J^ka is nonzero, so relative minimality gives Ja=L0.
  Then a=ta with t∈J, and the already proved unit 1−t forces a=0,
  contradiction. Nil one-sided I⊆J has I^k⊆J^k=0 by the finite product
  definition. The source exercise remains visible with its mechanism supplied.
- The stated Hopkins–Levitzki equivalence applies to ALL modules under
  J^q=0 and R/J semisimple. On N_k=J^kM/J^(k+1)M, both changes of
  representatives in the quotient action are checked. Its R and R/J
  submodules coincide. Either chain condition descends from M, and the
  approved semisimple criterion makes every N_k a finite sum of simples.
  To lift a composition series, all bases are B=J^(k+1)M. The explicit
  linear bijection U_(t+1)/U_t→(U_(t+1)/B)/(U_t/B) has exactly kernel
  U_t in the numerator description. Finitely many finite pieces are
  concatenated after deleting repeated boundaries/zero pieces. This proves
  finite length for BOTH hypotheses without presupposing length additivity.
- Applied to the regular Artinian module after the earlier radical results,
  HL proves left Noetherian. A finitely generated module is a finite sum
  of cyclic Artinian quotients, then HL gives all three conditions. The
  zero generator list and zero module are included. No commutativity is
  silently added; the commutative corollary is a stated special case.
- The source nonunital exception is preserved as the zero-product ring on
  the Prüfer p-group. With p PRIME, every proper subgroup is finite:
  unbounded orders contain every P_n; bounded orders lie in finite P_N.
  Thus DCC holds while P1<P2<... defeats ACC. All additive subgroups are
  ideals and no identity exists. The final radical-nilpotent-ideal
  corollary follows directly from J being two-sided nilpotent and the
  proved semisimple criterion. This never applies unital unit criteria to
  the nonunital example.

No external reference is claimed as needed or inspected for these direct
proof reconstructions. Dependencies in 05-14 are approved and occur before
use; there is no appeal to a later unproved result.

## Finding, correction and final recheck

The only requested precision was to state p PRIME explicitly before defining
the Prüfer group in `lec15:nonunital-counterexample` (E38). The author added
that phrase only to the active frame, updated the ledger, rebuilt and refreshed
the complete manifest. I reread the final source, checked the new fingerprints,
and individually reinspected PDF pages 39-41. The hypothesis is now explicit
and readable; the subgroup proof uses exactly that assumption. The inactive
archive remains byte-identical. The finding is resolved.

## Visual and diagram acceptance

All 42 pages were inspected, with critical and diagram pages individually
checked as recorded above. The cyclic quotient triangle, diagonal embedding
triangle and quotient-factor square have correct domains, codomains and
commuting paths. The factor square uses the same B on both top/right
quotients. Persian direction, displayed equations, long source arguments and
proof endings remain legible; no clipping, overlap or missing glyph occurs.
The final log has no overfull-box, missing-character or undefined-control
warning. Shared template diagnostics show no visible defect. All exact
fingerprints match the corrected frozen handoff and current manifest.

- [x] All 29 source images and Q01-Q03 independently reconciled.
- [x] Every essential argument and boundary case reconstructed/challenged.
- [x] All 42 pages and three diagrams checked, final change and neighbors rechecked.
- [x] Sole review finding resolved; no remaining mathematical or visual limitation.
- [x] Separate final approval for the exact corrected draft above.
