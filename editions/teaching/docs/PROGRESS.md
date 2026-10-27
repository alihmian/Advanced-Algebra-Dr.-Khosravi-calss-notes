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
| 05 | Maximal Submodules | `changes-requested` | [author](editorial/05.md) | [final review](reviews/05.md) |
| 06 | Simple and Semisimple Modules | `ready-for-review` | [author](editorial/06.md) | [final review](reviews/06.md) |
| 07 | Homomorphisms | `ready-for-review` | [author](editorial/07.md) | [final review](reviews/07.md) |
| 08 | Direct Sums | `ready-for-review` | [author](editorial/08.md) | [final review](reviews/08.md) |
| 09 | Free Modules | `authoring` | [author](editorial/09.md) | [final review](reviews/09.md) |
| 10 | Noetherian and Artinian Modules | `authoring` | [author](editorial/10.md) | [final review](reviews/10.md) |
| 11 | Noetherian and Artinian Modules, continued | `authoring` | [author](editorial/11.md) | [final review](reviews/11.md) |
| 12 | Noetherian and Artinian Rings | `copied-not-edited` | [author](editorial/12.md) | [final review](reviews/12.md) |
| 13 | Length of a Module | `copied-not-edited` | [author](editorial/13.md) | [final review](reviews/13.md) |
| 14 | Primitive Rings | `copied-not-edited` | [author](editorial/14.md) | [final review](reviews/14.md) |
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

- Coordinator: `/root`, shared files and integration.
- Pilot 04 author: `/root/author04`; final reviewer: `/root/reviewer`.
- `/root/course_audit`: read-only course reconnaissance; does not approve lectures.
- Pilot 04 passed independent review: 11 source pages, 33 content frames, four
  editable proof diagrams; all 35 rendered PDF pages independently inspected.
  Exact reviewed draft exported to `output/pdf/lecture-04-teaching.pdf`.
- Reviewed and exported: 02 (17 PDF pages), 03 (18 PDF pages, one wording
  correction independently rechecked), 04 (35 PDF pages). Exact hashes are in
  their separate review records and checked by the export helper.
- Lecture 01: all 18 source pages reconciled; 44 content frames and seven
  diagrams, all 46 rendered pages self-checked; frozen for independent review.
- Active authors: 10 `/root`, 11 `/root/course_audit`, 09 `/root/author04`.
  Lecture05 has one essential correspondence-proof correction with its author;
  stable06,07,08 await `/root/reviewer`. Lecture01 passed separate recheck.
  Reviewer checks stable drafts in readiness order; usage interruption is not approval.
- Environment: `make doctor` passed; all 21 immutable source fingerprints and
  193 source-page counts verified. This is environment/source verification only.
- Rendering helper: `scripts/review_pdf.py`, run using the bundled Python with
  Pillow, writes numbered page images and navigation sheets under `build/visual/`.
  Rendering is not an approval; every frame still requires visual inspection.
- All remaining source variants have also been rendered under
  `build/source-pages/`; originals are unchanged.
