# Independent final review: lecture 13

- Status: `approved`
- Reviewer agent: `/root`
- Author agent: `/root/course_audit` (distinct from reviewer).
- Review date: 2026-10-27.
- Baseline commit: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Section SHA-256: `e2ae08870aa3f7c8f6742bfbf368453d95544c2d7cc2947bc0b8aaf51b515f3f`
- PDF SHA-256: `bb6a1b4696b90f3c1011c4e7bcc298fcf4cf3a0ff99b49c2bb5cf238b5395237`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`
- Source: `sources/lectures/13 Length of a Module.pdf`, variant `primary`, all eight actual handwritten images inspected at 150 dpi.
- Source SHA-256: `5749e66cabff6cd47f47053f09cdb2576bc399eaef11ac25101c015c0d6b883d`.
- Preview/log: `build/lecture-13.pdf`, `build/lecture-13.log`.
- Render evidence: `build/visual/author13/manifest.json`, exact final PDF; all 30 PDF pages read in eight four-page sheets, with pages 9, 14, 17, 28 and 30 individually inspected at 125 dpi.

## Coverage and independent reconstruction

The author froze the draft before this review. I read all active TeX, the
complete editorial ledger, frozen original lecture ledger and Q01 question
source, then compared all eight actual source images. Every source topic and
exercise is accounted for: series/refinement, factors, composition series,
Z9 and Z, length, proper-submodule inequality, equal lengths and refinement,
simple powers, both chain conditions, subquotients, eventual image/kernel
results and Fitting. The source states the length/refinement part under its
Jordan-Hölder heading; the edited title accurately limits that claim and
introduces no unproved factor-multiset uniqueness theorem. Historical source
uncertainty is resolved editorially, not attributed to a user answer.

- Weak series permit repeats, but composition factors are nonzero simple
  modules, so composition series are strict. Deleting repeats is needed before
  refining to a strict composition series. The length-zero series has only
  endpoint 0, making ell(0)=0 and ell(M)=0 iff M=0 consistent. Projection to
  each coordinate gives the claimed simple factors of a finite simple sum;
  the empty sum and both Z9 factors work.
- Reconstructed the intersection-series proof from the actual natural map.
  Its kernel is M_(i-1) intersect N. Its image lies in the SIMPLE factor,
  hence is zero or everything. Deleting equal intersections yields a
  composition series for N of length at most n. If all images were nonzero,
  surjectivity of that very map, together with M_(i-1) contained in N,
  lifts x+M_(i-1) to t in M_i intersect N and forces x in N. Induction would
  give M contained in N. Thus a proper N forces at least one zero factor
  and length at most n-1. Mere abstract isomorphism of factors would not
  establish this; the repaired proof uses the necessary natural surjection.
- This first establishes finite length for ALL submodules. Consequently the
  proper-submodule inequality can be applied successively within any finite
  strict chain, with no circular assumption about equal composition lengths.
  Integer length increases bound every strict chain by n. Minimum length and
  that bound force each composition length equal n. In refinement, nonsimple
  NONZERO B/A admits 0<U<B/A; correspondence gives A<L<B. Each insertion
  increases the strict-chain count, so finitely many insertions suffice.
- Under h:S^m to T^n, induced factor maps and h inverse transport the series
  and its simple factors. Equal lengths give m=n. Precomposition with h is
  invertible on additive Hom groups; restrictions to finitely many summands
  give the displayed finite direct-sum decomposition. If S and T were
  nonisomorphic, Schur makes every factor zero. Yet the first coordinate
  projection on T^n is nonzero. Positive exponents and nonzero simples are
  essential and stated. No unsupported R-module structure on Hom is used.
- Finite length bounds strict changes in either chain direction, yielding
  both ACC and DCC. Conversely, as long as M_i is proper, its quotient is
  Artinian and NONZERO, so it has a minimal nonzero (simple) submodule.
  Preimages give a genuine strict ascending chain; ACC forces reaching M,
  rather than merely stabilizing at a proper endpoint. Zero is handled
  separately. Subquotient finite length then follows from the already
  established inheritance of both chain conditions in lecture 11.
- For images, I_(r+1) is contained in I_r and equals f(I_r); DCC gives eventual
  I_a=I_(2a). For each x choose y with f^a(x)=f^(2a)(y), so x=f^a(y)+
  (x-f^a(y)) lies in I_a+K_a. For kernels, K_r is contained in K_(r+1),
  and equals the preimage recurrence K_(r+1)=f inverse(K_r). ACC gives
  K_b=K_(2b). An x=f^b(y) in K_b implies y in K_(2b)=K_b, hence x=0.
  Each argument uses exactly the single chain condition claimed.
- Q01 is fully resolved: one equality in either chain propagates forever
  by its image/preimage recurrence. Among the first n+1 transitions indexed
  0 through n, all strict would contradict the proved bound. An equality
  therefore occurs at some index at most n and propagates to n. Thus
  I_n=I_(2n) and K_n=K_(2n), which justify the TWO preceding element arguments
  at the exact exponent n=ell(M). For n=0, M=0 and f^0=id_0; both image and
  kernel are zero. Persistence also proves the statement for every r>=n.
- The last addition map from the external sum is linear and onto by the
  sum equality, and has zero kernel by the intersection equality. Its two
  inclusion paths really give u and v in M. This explains the internal sum
  without replacing a surjection by an unproved isomorphism.

## Counterexample and boundary challenges

- Repeats can artificially lengthen a weak series (0,0,S), whereas a simple
  factor cannot be zero. The deck distinguishes these, so its chain bound
  never counts weak transitions as strict ones.
- If m=n=0, S^m and T^n agree for distinct simples (for example Z2 and Z3).
  Thus positive exponents in the simple-power result are necessary.
- Z is Noetherian but has no composition series; the Prüfer group is
  Artinian but not Noetherian. Neither single condition suffices for finite
  length. Multiplication by 2 on Z has zero kernel intersections but the
  positive-power image is proper, challenging the sum claim without DCC.
  Multiplication by p on the Prüfer group is onto with nonzero kernels,
  challenging the intersection claim without ACC. The stated hypotheses pass.
- For a two-dimensional nilpotent Jordan block, image(f)=kernel(f) is a
  nonzero line, so exponent 1 fails the direct decomposition whereas length
  exponent 2 works. Eventual stabilization alone would not supply the numeric
  length bound; the independent recurrence/count proof does supply it.
- For invertible or zero f on a nonzero simple module (length 1), the two
  extremal decompositions work. Zero modules, zero rings, empty sums and
  zero submodules cause no unmentioned choice of a nonzero element.

These arguments were reconstructed independently from the source and the
paused teaching draft. No uninspected outside reference is claimed. Earlier
quotient correspondence, Schur and chain-inheritance prerequisites are in
separately approved lectures 04, 05, 07, 08, 10 and 11. No later theorem or
length-additivity formula is assumed.

## Diagrams, readability and acceptance

All four editable diagrams have correct domains, arrow directions and
identities: the intersection quotient square; inclusion refinement through
q inverse(U); the nonzero composition pi_1 h; and the addition isomorphism
with both natural inclusion paths. All 30 pages, including cover/divider,
were visually read; all diagram pages and the exact-bound proof were also
inspected individually. Persian and Latin direction, equations, superscripts,
arrow labels, margins and proof transitions are readable. No clipping,
overlap, missing glyph or excessive density was found. The build log has no
overfull box, missing-character, undefined-control or fatal diagnostic.
Inherited theme messages show no visible defect in this reviewed render.
Final fingerprints were recomputed and match the rendered manifest.

| Priority | Finding | Required change | Status |
| --- | --- | --- | --- |
| None | No substantive mathematical, source-coverage or visual defect found. | None. | Exact stable draft approved. |

- [x] All eight source pages and Q01 disposition reconciled.
- [x] All critical proofs reconstructed and boundary cases challenged.
- [x] Prerequisites and noncommutative/additive conventions checked.
- [x] Four diagrams and all 30 PDF pages visually inspected.
- [x] Distinct author/reviewer and exact three fingerprints recorded.
- [x] No substantive unresolved finding or mathematical limitation.

Conclusion: approved for the exact draft/configuration above. Coordinator may
export its PDF and records; later substantive edits reopen review.
