# Lecture 02: Zorn's Lemma

- Status: `reviewed`.
- Author: `/root/course_audit`.
- Baseline: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- Editable lecture: `sections/section2.tex`.
- Frozen original ledger read with `git show BASE:docs/lectures/02.md`.
- Independent final reviewer: `/root/reviewer`, report `docs/reviews/02.md`.
- Final reviewed PDF: `output/pdf/lecture-02-teaching.pdf` (not exported by author).

## Sources and scope

All five actual handwritten page images were read at 150 dpi in
`build/source-pages/lecture-02/primary/page-1.png` through `page-5.png`.
The immutable source is `sources/lectures/02 Zorns Lemma.pdf`, variant `primary`,
SHA-256 `c42b962b7bcb8f17957063869b6244e09d3d0098c760af5bae89d0d13ff74ce3`.

The frozen ledger had no source audit, substantive question entries, or
numbered baseline questions. Its absence of questions was not treated as
mathematical approval. The complete existing active draft was inspected and
preserved verbatim as comments after the teaching frames. The new draft has
15 content frames, plus course cover and lecture divider (17 PDF pages).

The lecture retains every source item: existence of a prime minimal over a
proper ideal, its definition and interval exercise, contraction/extension,
contraction of a prime, prime avoidance with the source's general
addition/multiplication-closed subset, commutative nil/Jacobson radicals,
nilradical equals nilpotents, and both closing exercises. No source exercise
was solved gratuitously or reassigned to another lecture.

## Dependencies and conventions

- The entire lecture explicitly uses commutative unital rings and unital ring
  homomorphisms; commutativity is a local assumption, not a course-wide default.
- `lec01:maximal-over-ideal` supplies a maximal ideal above a proper ideal;
  maximal ideals are proper and prime. `lec01:nonzero-spectrum` records the
  nonzero-ring boundary. The hypothesis `I<R` already excludes the zero ring
  from the minimal-prime existence statement.
- `lec01:prime-disjoint-multiplicative-set`, with proofs at
  `lec01:prime-disjoint-chain` and `lec01:prime-disjoint-proof`, supplies the
  prime disjoint from `{1,x,x^2,...}`. Minimal-prime existence alone is **not**
  used to infer this disjointness. This dependence was coordinated with the
  lecture 01 author and independently confirmed against source 01 pp. 16-17
  by the final reviewer before draft review.
- Zorn, ideals, prime/maximal ideals, ring maps and ideal-generated finite sums
  are lecture 01 prerequisites. No later theorem is imported.
- `Min(I)` denotes the set of primes minimal over `I`, so `P in Min(I)`, not
  `P = Min(I)`. The symbol `T` replaces the source's subset `I` inside prime
  avoidance only, to distinguish that subset from the earlier ideal.
- The zero ring is allowed in the radical statements. Empty intersections of
  ideals are understood to be `R`; both radicals are then the zero ring and
  the nilpotent characterization is valid. All other impossible zero-ring
  prime hypotheses give vacuous implications. The prime avoidance statement
  also explicitly handles the empty subset `T`.
- `J(R)` is the commutative Jacobson radical; the alternative source notation
  `mathcal J(R)` is retained in prose. Lecture 03's calligraphic `N(R)` is a
  different, locally defined union of maximal ideals. Labels
  `lec02:radical-definitions` and `lec02:nilradical-theorem` were coordinated
  with the lecture 03 author.

## Baseline question dispositions

| Baseline issue | Editorial disposition | Reason |
| --- | --- | --- |
| No numbered issue in the frozen 02 ledger | Full independent audit of all five images and copied claims | The original ledger is an unverified template; no pending-user decision is carried into this edition. |

No remaining mathematical limitation or undecidable source-intent question
was found. The small notation/proof defects below were resolved editorially,
without claiming they are confirmed readings of the handwriting.

## Mathematical and pedagogical changes

| ID | Source problem and page | Teaching formulation / completed argument | Affected labels (`lec02:` prefix) |
| --- | --- | --- | --- |
| L02-E01 | Minimal-prime statement and abbreviated setup, p. 1 | Explicit proper `I`, commutative unital context, reverse order, and nonempty prime poset from lecture 01. | `minimal-prime-existence` |
| L02-E02 | Source jumps from one prime omitting `a` to membership of `b` in all primes, pp. 1-2 | For arbitrary `C` compare `B⊆C` and `C⊆B`; use primality in the second case. Check intersection is an ideal, proper, and contains `I`. | `prime-chain-intersection` |
| L02-E03 | “Meaning of maximality...” unfinished; `Min` notation ambiguous; copied interval exercise malformed, p. 2 | Explain upper bounds in reverse inclusion including empty chain; turn maximality into minimality; use set notation `P∈Min(I)`; restore the explicit prime `P` hypothesis in the source exercise. | `minimal-prime-conclusion`, `minimal-prime-exercise` |
| L02-E04 | Contraction/extension shorthand and image warning, p. 2 | Define extension by finite sums, verify closure and smallest-ideal property, retain commutative setting, and give `Z→Q` as a concrete image-not-ideal witness. Dense material split into two normal-font frames. | `contraction-extension`, `extension-versus-image` |
| L02-E05 | One-line prime contraction proof, p. 3 | Show properness using preservation of identity; calculate `φ(ab)=φ(a)φ(b)`; apply primality and translate back. | `prime-contraction` |
| L02-E06 | Prime-avoidance theorem and base argument abbreviated, p. 3 | Preserve the stronger source scope: `T` needs only closure under addition and multiplication, not idealness. Handle empty `T`, prove opposite memberships and both base-case contradictions. | `prime-avoidance`, `avoidance-base` |
| L02-E07 | Induction assumes without explanation that every smaller subfamily fails to cover, p. 3 | Removing one ideal leaves at least `n-3` primes, so induction would give containment in one ideal; hence select each `a_j` outside all others. A prime can be chosen as last index since `n≥3`. | `avoidance-induction` |
| L02-E08 | Copied last case repeats `P_(k+1)` where `P_j` is required, p. 4 | Separate `j<n` from `j=n`; the product is inside each earlier ideal and outside the final prime. The sum consequently lies outside every ideal while remaining in `T`. | `avoidance-construction` |
| L02-E09 | Broad radical definitions inherit context, p. 4 | Keep commutative/unital scope explicit; explain reverse inclusion of intersections from `Max⊆Spec`. Preview the later noncommutative treatment without using it. | `radical-definitions` |
| L02-E10 | Nilpotent proof suppresses repeated primality and the copied display is malformed, p. 5 | State `n≥1`; iterate `x^k∈P⇒x∈P or x^(k-1)∈P` to obtain one inclusion. | `nilradical-theorem` |
| L02-E11 | Converse uses the previous lecture's disjoint-prime result, p. 5 | Construct multiplicative `S`, check `0∉S`, cite the exact lecture 01 theorem in source dependency comments and visible prose, and apply contraposition. No localization or unproved later tool added. | `nilradical-proof-converse` |
| L02-E12 | Closing exercises, p. 5 | Preserve both as exercises; define `R^×` so the unit criterion is usable. This criterion is not silently used as a proved dependency in this lecture. | `radical-exercises` |

## References actually inspected

1. [Stacks Project, Lemma 10.17.2, tag 00E0](https://stacks.math.columbia.edu/tag/00E0),
   items (3)-(4) and their proof: minimal-prime existence/interval formulation;
   item (7): radical as intersection of primes. Inspected 2026-10-26. The slides
   retain the source's elementary disjoint-prime argument rather than importing
   the reference's localization proof.
2. [Stacks Project, Lemma 10.15.2, tag 00DS](https://stacks.math.columbia.edu/tag/00DS),
   statement and proof: standard prime avoidance with all but two ideals prime.
   Inspected 2026-10-26. That reference assumes the avoiding set is an ideal;
   the stronger source version is justified independently by the displayed
   product-and-sum induction, whose only uses of `T` are its two closures.

These references verify the mathematics; they do not determine source intent
or expand the course scope. No quotation was inserted into the Persian deck.

## Proof diagrams and visual decisions

Four editable TikZ diagrams use normal-sized mathematical labels, explicit
`LTR`, and `>=Stealth`, following the approved pilot pattern:

- `minimal-prime-conclusion`: inclusions `I→L→Q_2→Q_1` and `L→Q_1`
  depict the intersection lying below a chain in inclusion order. Both paths
  are the same inclusion; the prose explains why the order for Zorn reverses.
- `prime-contraction`: the square has `R→S` given by `φ`, inclusions of
  `P^c` and `P`, and bottom restriction `φ|_(P^c):P^c→P`. All arrows are
  type-compatible and both paths agree pointwise.
- `avoidance-construction`: two premise arrows `u∈P_j`, `a_n∉P_j` converge
  on the proof consequence `u+a_n∉P_j` for `j<n`. This is a proof-dependency
  diagram, not a claim of linear maps between those statements. The final
  prime case is treated separately in adjacent prose.
- `nilradical-proof-converse`: the chain `0∉S→Q∩S=∅→x∉Q` records the
  earlier disjoint-prime theorem followed by `x∈S`. The fixed multiplicative
  definition of `S` is displayed above; the first arrow is justified under
  those hypotheses, not for an arbitrary subset.

The source's long paragraphs are separated by construction, argument and
conclusion. Normal body font is retained. A first build found one 5.54pt
vertical overflow in the extension frame; the author split it and the final
build has no overfull boxes or missing-glyph reports.

### Source coverage: primary

| PDF page | Teaching frames (`lec02:` prefix) | Mathematical audit | Editorial decisions |
| --- | --- | --- | --- |
| 1 | `minimal-prime-existence`, `prime-chain-intersection`, start of `minimal-prime-conclusion` | Every setup, order and chain step accounted for; essential comparison completed | E01-E03 |
| 2 | end of `prime-chain-intersection`, `minimal-prime-conclusion`, `minimal-prime-exercise`, `contraction-extension`, `extension-versus-image` | Minimality/definition/exercise and contraction/extension/image note retained | E02-E04 |
| 3 | `prime-contraction`, `prime-avoidance`, `avoidance-base`, `avoidance-induction` | Properness and induction justified; stronger subset scope retained | E05-E07 |
| 4 | end of `avoidance-induction`, `avoidance-construction`, `radical-definitions` | Every product/sum case and both radicals/inclusion accounted for | E07-E09 |
| 5 | `nilradical-theorem`, `nilradical-proof-converse`, `radical-exercises` | Both directions complete; two source exercises retained unsolved | E10-E12 |

## Author self-check and handoff

- [x] Every actual source page and item read and accounted for.
- [x] Mathematical hypotheses, constructions and essential inferences reconstructed.
- [x] No numbered baseline questions omitted; new defects resolved with reasons.
- [x] Diagrams checked for types, labels, commuting paths or proof implications.
- [x] Final isolated build and final all-page render inspection recorded below.
- [x] Stable draft handed to the independent final reviewer with fingerprints.
- [x] Separate final reviewer approved the unchanged draft; no correction was requested.

### Final author verification and stable handoff (2026-10-26)

`make lecture LECTURE=02` succeeds. Command output is
`build/author02-build.log`; TeX diagnostics are `build/lecture-02.log`.
There are no overfull boxes, missing characters, undefined-control errors or
unresolved mathematical limitations. The existing unicode-math compatibility
messages, underfull cover boxes and two-per-content-frame endL/endR diagnostic
pattern remain; all rendered Persian prose, math and diagrams were inspected
and show no direction defect. No shared configuration was patched.

The bundled Python ran `scripts/review_pdf.py build/lecture-02.pdf --name
author02 --dpi 125 --columns 2 --rows 2`. All 17 pages were inspected on the
five contact sheets in `build/visual/author02/`; all four diagram frames were
checked, and final revised PDF pages 3, 13 and 16 were additionally inspected
individually. Cover/divider and every content frame are legible, within page
bounds, and free of overlap. The full page images and manifest remain there.

- Section SHA-256: `36c8f248f4e9eb433c78f35e9930cf6ada54610823df40b70cb5836493590d72`
- PDF SHA-256: `c2d1e82debdfc4612190f88d6bbd91ddcc8e7a229249b022d3dc93fb710a9c95`
- Configuration SHA-256: `743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`

`/root/reviewer` independently approved this exact draft on 2026-10-26 after
reading all five source images, reconstructing critical proofs, and inspecting
all 17 rendered pages and four diagrams. No changes were requested. The report
is `docs/reviews/02.md`; all three fingerprints above remain unchanged.
The author has kept the reviewed slides frozen. The coordinator owns final
export and the reviewed milestone commit.


### Coordinator-authorized inactive archive preservation (2026-10-28)

The complete frozen baseline is now encoded directly as percent-space comments
from `git show` bytes, preserving original trailing spaces and EOF exactly.
This removes the archive-only added terminal LF from the newline-less original.
The prefix before the archive remains byte-identical, with 15 active frames
and 15 labels unchanged. Build and exported PDF bytes are unchanged;
no rebuild or mathematical edit was made. See `docs/preservation-audit.md` for
the before/after source hashes and unchanged prefix/PDF hashes. The separate
reviewer/coordinator must rebind the existing approval to the new section hash;
this preservation operation is not a new final review.
