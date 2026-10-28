# Advanced Algebra: reviewed teaching edition

All20 supplied lectures are mathematically edited and independently reviewed.
The combined Persian Beamer course has529 pages,508 content frames and92
editable TikZ/TikZ-CD diagrams. Every source page is accounted for, including
both lecture15 variants. The original transcription and source PDFs are unchanged.

- [Combined reviewed course](output/pdf/advanced-algebra-teaching.pdf)
- [Individual lectures, page ranges and records](output/README.md)
- [Complete course pack](output/advanced-algebra-teaching-course.zip)
- [Integration acceptance](docs/INTEGRATION.md) and [work ledger](docs/PROGRESS.md)
- [Exact delivery manifest](output/manifest.json)

Editable lectures are in `sections/sectionN.tex`; all mathematical corrections,
proof additions and source decisions are in `docs/editorial/NN.md`. Separate
final reviews are in `docs/reviews/NN.md`. Each approval binds exact source,
PDF and configuration hashes. Inactive comments preserve each complete frozen
starting draft. The baseline is commit
`5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.

## Rebuild and revise

Use the existing XeLaTeX/XePersian, XB Roya and Wildcat setup. The theme remains
an external read-only link; set `WILDCAT_REPO` if its checkout is elsewhere.
The ZIP includes the editable course and records, without duplicating original
handwritten PDFs, external theme/fonts or working build images.

```sh
make lecture LECTURE=04
make slides
make check-sources
```

The supplied originals and manifest remain at `../../sources/` relative to this
edition. Read [conventions](docs/COURSE_CONVENTIONS.md), [workflow](docs/WORKFLOW.md)
and [agent guidance](AGENTS.md) before a revision. Later substantive changes
reopen the affected independent review. `scripts/edition_status.py` exports only
exact approved drafts; `scripts/audit_course.py --combined` checks final bindings.
The PDF audit helpers require pypdf/Pillow from the bundled Python runtime.
