# Teaching-edition work queue

Lecture sources began as independent copies of the frozen transcription
baseline. The table records actual authoring and independent approval.
Pilot lecture 04 first; calibrate depth and diagrams internally, then process
01-03 and 05-20 in parallel with one author per lecture. No user-answer gate.

| Lecture | Topic | Status | Editorial record | Independent final review |
| --- | --- | --- | --- | --- |
| 01 | Introduction | `reviewed` | [author](editorial/01.md) | [final review](reviews/01.md) |
| 02 | Zorn's Lemma | `reviewed` | [author](editorial/02.md) | [final review](reviews/02.md) |
| 03 | Introduction, continued | `reviewed` | [author](editorial/03.md) | [final review](reviews/03.md) |
| 04 | Modules | `reviewed` | [author](editorial/04.md) | [final review](reviews/04.md) |
| 05 | Maximal Submodules | `reviewed` | [author](editorial/05.md) | [final review](reviews/05.md) |
| 06 | Simple and Semisimple Modules | `reviewed` | [author](editorial/06.md) | [final review](reviews/06.md) |
| 07 | Homomorphisms | `reviewed` | [author](editorial/07.md) | [final review](reviews/07.md) |
| 08 | Direct Sums | `reviewed` | [author](editorial/08.md) | [final review](reviews/08.md) |
| 09 | Free Modules | `reviewed` | [author](editorial/09.md) | [final review](reviews/09.md) |
| 10 | Noetherian and Artinian Modules | `ready-for-review` | [author](editorial/10.md) | [final review](reviews/10.md) |
| 11 | Noetherian and Artinian Modules, continued | `reviewed` | [author](editorial/11.md) | [final review](reviews/11.md) |
| 12 | Noetherian and Artinian Rings | `authoring` | [author](editorial/12.md) | [final review](reviews/12.md) |
| 13 | Length of a Module | `authoring` | [author](editorial/13.md) | [final review](reviews/13.md) |
| 14 | Primitive Rings | `authoring` | [author](editorial/14.md) | [final review](reviews/14.md) |
| 15 | Jacobson Radical | `copied-not-edited` | [author](editorial/15.md) | [final review](reviews/15.md) |
| 16 | Nakayama's Lemma and Exact Sequences | `copied-not-edited` | [author](editorial/16.md) | [final review](reviews/16.md) |
| 17 | Injective and Projective Modules | `copied-not-edited` | [author](editorial/17.md) | [final review](reviews/17.md) |
| 18 | Injective and Projective Modules, continued | `copied-not-edited` | [author](editorial/18.md) | [final review](reviews/18.md) |
| 19 | Tensor Products | `copied-not-edited` | [author](editorial/19.md) | [final review](reviews/19.md) |
| 20 | Tensor Products, continued | `copied-not-edited` | [author](editorial/20.md) | [final review](reviews/20.md) |

Statuses: `copied-not-edited` -> `authoring` -> `ready-for-review` ->
`changes-requested` / `reviewed`. The coordinator alone updates this index and
shared files. Review approval must be written by a separate agent after the
author self-check, and must be rechecked after substantive changes.

Course-wide integration review remains pending: definitions/prerequisites,
consistent hypotheses and notation, cross-lecture references, diagram style,
combined build, and final rendered boundaries. Missing lecture 22 is outside
this supplied 01-20 source set; do not invent additional source lectures.

## Active coordination, 2026-10-27

- Coordinator `/root` owns shared conventions, queue, exports and integration.
- Lectures 01-09 and 11 have separate final approval. Exported PDFs and copied
  editorial/review records bind the exact source, PDF and configuration hashes.
  Review corrections in 01, 03 and 05 were independently rechecked.
- Lecture 10 is stable and handed to `/root/reviewer`: all eight source pages,
  21 content frames, five diagrams, all 23 PDF pages self-checked.
- Active authors: 12 `/root/author04`, 13 `/root/course_audit`, 14 `/root`.
  The coordinator separately reviews 13 (and approved 08); `/root/reviewer`
  reviews 10, 12 and later stable lectures. An author never approves their own.
- Next assignments: `/root/course_audit` authors 15 after 13; `/root/author04`
  authors 16 after 12. Preserve both lecture 15 variants and compare exact pages.
- Environment/source verification: `make doctor` passed; all 21 immutable PDF
  fingerprints and 193 source pages verified. All variants have working renders
  in this edition's `build/source-pages/`; originals remain unchanged.
- `scripts/review_pdf.py` with the bundled Python renders all-page evidence;
  `scripts/edition_status.py --export` refuses unapproved or changed drafts.
- Remaining 17-20 are copied starting material. Full independent review and
  combined consistency/build/visual checks remain before course-wide export.
