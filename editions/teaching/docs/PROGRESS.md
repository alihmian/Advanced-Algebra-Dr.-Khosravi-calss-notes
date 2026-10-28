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
| 12 | Noetherian and Artinian Rings | `reviewed` | [author](editorial/12.md) | [final review](reviews/12.md) |
| 13 | Length of a Module | `reviewed` | [author](editorial/13.md) | [final review](reviews/13.md) |
| 14 | Primitive Rings | `reviewed` | [author](editorial/14.md) | [final review](reviews/14.md) |
| 15 | Jacobson Radical | `reviewed` | [author](editorial/15.md) | [final review](reviews/15.md) |
| 16 | Nakayama's Lemma and Exact Sequences | `reviewed` | [author](editorial/16.md) | [final review](reviews/16.md) |
| 17 | Injective and Projective Modules | `reviewed` | [author](editorial/17.md) | [final review](reviews/17.md) |
| 18 | Injective and Projective Modules, continued | `reviewed` | [author](editorial/18.md) | [final review](reviews/18.md) |
| 19 | Tensor Products | `reviewed` | [author](editorial/19.md) | [final review](reviews/19.md) |
| 20 | Tensor Products, continued | `ready-for-review` | [author](editorial/20.md) | [final review](reviews/20.md) |

Statuses: `copied-not-edited` -> `authoring` -> `ready-for-review` ->
`changes-requested` / `reviewed`. The coordinator alone updates this index and
shared files. Review approval must be written by a separate agent after the
author self-check, and must be rechecked after substantive changes.

Course-wide integration review remains pending: definitions/prerequisites,
consistent hypotheses and notation, cross-lecture references, diagram style,
combined build, and final rendered boundaries. Missing lecture 22 is outside
this supplied 01-20 source set; do not invent additional source lectures.

## Active coordination, 2026-10-28

- Coordinator `/root` owns shared conventions, queue, exports and integration.
- Lectures 01-19 have separate final approval and are exported, subject only
  to the comment-only source-fingerprint rebind for archives 02/03/04.
  Corrections in 01, 03, 05, 15 and 17 were independently rechecked.
- Lecture 20 is in separate final review by `/root/reviewer`; its 36 content
  frames, four diagrams and all 38 PDF pages were self-checked. Its stable
  source/PDF/configuration fingerprints are unchanged.
- The combined draft builds to 529 pages (508 content frames, 20 dividers,
  one cover), with 92 editable diagrams. All 529 rendered bodies are pixel
  identical to the isolated PDFs above the footer band at 100 dpi.
  Coordinator inspected cover and all 20 divider/first/last boundaries.
  All nine PDF course-link annotations resolve to the intended earlier pages;
  no missing/duplicate labels or content build warnings were found.
- Author04's read-only convention/dependency audit is finishing; source
  preservation audit confirms all 21 immutable PDFs /193 pages unchanged and
  all 20 complete inactive archives byte-identical to the frozen baseline.
  The small 02/03/04 archive repairs did not alter active TeX or PDFs.
- Final tasks: approve 20, rebind 02/03/04 archival fingerprints, run strict
  all-course export audit, record combined acceptance and package deliverables.
- Both lecture 15 source variants are preserved: A1-16 is the working order,
  B1-12 duplicates its mathematics, and B13 ends after the theorem statement.
  The longer A-only proof/consequences are retained with exact provenance.
- Environment/source verification: `make doctor` passed; all 21 immutable PDF
  fingerprints and 193 source pages verified. All variants have working renders
  in this edition's `build/source-pages/`; originals remain unchanged.
- `scripts/review_pdf.py` with the bundled Python renders all-page evidence;
  `scripts/edition_status.py --export` refuses unapproved or changed drafts.
- Course-wide final export remains pending the exact acceptance tasks above.
