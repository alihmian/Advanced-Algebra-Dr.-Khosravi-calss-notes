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
| 10 | Noetherian and Artinian Modules | `reviewed` | [author](editorial/10.md) | [final review](reviews/10.md) |
| 11 | Noetherian and Artinian Modules, continued | `reviewed` | [author](editorial/11.md) | [final review](reviews/11.md) |
| 12 | Noetherian and Artinian Rings | `ready-for-review` | [author](editorial/12.md) | [final review](reviews/12.md) |
| 13 | Length of a Module | `reviewed` | [author](editorial/13.md) | [final review](reviews/13.md) |
| 14 | Primitive Rings | `ready-for-review` | [author](editorial/14.md) | [final review](reviews/14.md) |
| 15 | Jacobson Radical | `authoring` | [author](editorial/15.md) | [final review](reviews/15.md) |
| 16 | Nakayama's Lemma and Exact Sequences | `authoring` | [author](editorial/16.md) | [final review](reviews/16.md) |
| 17 | Injective and Projective Modules | `copied-not-edited` | [author](editorial/17.md) | [final review](reviews/17.md) |
| 18 | Injective and Projective Modules, continued | `copied-not-edited` | [author](editorial/18.md) | [final review](reviews/18.md) |
| 19 | Tensor Products | `copied-not-edited` | [author](editorial/19.md) | [final review](reviews/19.md) |
| 20 | Tensor Products, continued | `ready-for-review` | [author](editorial/20.md) | [final review](reviews/20.md) |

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
- Lectures 01-11 and 13 have separate final approval. Exported PDFs and copied
  editorial/review records bind the exact source, PDF and configuration hashes.
  Review corrections in 01, 03 and 05 were independently rechecked.
- Lecture 12 is stable with `/root/reviewer`: all 12 source pages, 26 content
  frames, four diagrams, all 28 PDF pages self-checked.
- Lecture 14 is stable and queued after 12 for `/root/reviewer`: all five
  source pages, 24 content frames, four diagrams and 26 PDF pages self-checked.
- Lecture 20 is stable for `/root/reviewer`: all 13 source pages, 36 content
  frames, four diagrams, all 38 PDF pages self-checked. Its original archived
  source and final frame/page counts were verified after the final build.
- Active authors: 15 `/root/course_audit`, 16 `/root/author04`.
  After reviewing 14, `/root/reviewer` authors 17; root final-reviews 15-17.
  Then course_audit authors 18 and author04 authors 19; reviewer checks 18-20.
  An author never approves their own lecture.
- Preserve both lecture 15 variants and compare exact pages. Lecture 13 passed
  coordinator review with all 30 pages and four diagrams checked; no fixes.
- Environment/source verification: `make doctor` passed; all 21 immutable PDF
  fingerprints and 193 source pages verified. All variants have working renders
  in this edition's `build/source-pages/`; originals remain unchanged.
- `scripts/review_pdf.py` with the bundled Python renders all-page evidence;
  `scripts/edition_status.py --export` refuses unapproved or changed drafts.
- Lectures 17-19 still contain copied starting material until their author
  passes begin. Full independent review and combined consistency/build/visual
  checks remain before course-wide export.
