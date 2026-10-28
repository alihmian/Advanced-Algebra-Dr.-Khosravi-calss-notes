# Supplemental preservation audit

- Auditor: `/root/course_audit`, 2026-10-28.
- Scope: teaching `sections/section1.tex` through `section20.tex` and all original source PDFs.
- Frozen input: `5db5b6e74bdf618a9a5e45bb3ddb9bbb53ca50d2`.
- This checks preservation and package identity; it is not mathematical or final lecture approval.

## Initial archive comparison

Read each frozen file as bytes with `git show BASE:sections/sectionN.tex`.
Locate the inactive archive, remove exactly its added percent-space prefix
(or percent-only empty-line prefix), retain original line endings and compare
reconstructed bytes, including whitespace and EOF. All 20 historical regions
contain only comments or blank lines, with no escaped active TeX; no active
percent-catcode reassignment occurs before any archive.

| Lecture | Initial teaching archive lines | Frozen bytes | Initial exact comparison | Final result |
| --- | --- | ---: | --- | --- |
| 01 | 942–2139 | 49,092 | exact | exact |
| 02 | 340–603 | 10,115 | one added terminal LF | exact |
| 03 | 345–571 | 7,011 | four spaces removed on frozen line 211; terminal LF added | exact |
| 04 | 696–1291 | 42,105 | only frozen lines 558–1153 archived; active baseline lines 1–557 absent from archive | exact |
| 05 | 432–854 | 20,567 | exact | exact |
| 06 | 409–731 | 14,750 | exact | exact |
| 07 | 389–750 | 15,443 | exact | exact |
| 08 | 301–551 | 11,048 | exact | exact |
| 09 | 330–591 | 12,337 | exact | exact |
| 10 | 435–879 | 20,755 | exact | exact |
| 11 | 583–1043 | 23,135 | exact | exact |
| 12 | 580–1138 | 26,665 | exact | exact |
| 13 | 543–1017 | 19,216 | exact | exact |
| 14 | 455–781 | 16,695 | exact | exact |
| 15 | 891–1487 | 28,541 | exact | exact |
| 16 | 481–992 | 22,632 | exact | exact |
| 17 | 636–1148 | 22,474 | exact; final END marker also commented | exact |
| 18 | 590–986 | 17,652 | exact | exact |
| 19 | 651–1302 | 25,558 | exact | exact |
| 20 | 736–1298 | 20,333 | exact | exact |

Seventeen initial archives match exact bytes. Lecture 02 reconstructs 10,116
bytes instead of 10,115; 03 reconstructs 7,008 instead of 7,011. The existing
04 historical tail is itself an exact, 18,641-byte substring of the frozen file,
but is not the complete frozen archive. All original content remains recoverable
from the frozen Git commit. No mathematical claim is assessed by these findings.

## Original source verification

`make check-sources` exited 0 with this exact output:

```text
python3 scripts/lectures.py check
Verified 20 lectures, 21 PDFs, 193 pages, 139,471,004 bytes; all SHA-256 checks match.
PDF page counts verified with pdfinfo.
```

The inspected checker verifies the exact 01–20 lecture inventory, all 21 distinct
manifest paths, absence of missing/unlisted PDFs, every original byte count and
SHA-256, and actual page counts through `pdfinfo`. A separate path-set check
also found exactly the 21 manifest PDFs on disk. Both lecture 15 variants are
included separately. No original source was changed. The command was repeated after the archive
repairs with the identical successful output.

The original `sources/manifest.json` SHA-256 is
`4f5efe807bc12b8c3b4fe5f7f3258c5724639049808a35a06b9e535f07228f47`,
exactly the frozen value in `docs/BASELINE.json`. This identifies the complete
per-source expected hashes used in the successful check.

## Narrow preservation repair authorized by coordinator

After receiving the initial findings, coordinator `/root` explicitly authorized
repair of only the inactive archives in 02, 03 and 04. The author of 03/04 was
notified and acknowledged. The requested operation is direct percent-space
encoding of `git show` bytes with `splitlines(keepends=True)`, preserving original
EOF and trailing spaces. Existing prefixes must remain byte-identical, active
labels/frame counts must remain equal, and PDF bytes must remain unchanged.
No rebuild or active mathematics/configuration edit is authorized or needed.

The completed repair verification and before/after fingerprints are recorded
below. Existing independent approvals need their section fingerprints rebound
by the separate reviewer/coordinator; this report does not approve them.

### Completed repair verification

All three repairs pass exact reconstruction, prefix-byte identity, unchanged
active frame/label lists, and comment-only archive checks. No PDF was rebuilt.
Both build and exported PDFs remain byte-for-byte identical.

Lecture 02: archive lines 340–603, 10,115 restored bytes, 15 active frames / 15 labels unchanged. Original final LF: absent, retained exactly.

- Before section SHA-256: `b24092c69b97d5bf976f218896b486d34dc2ab6c700923103003755662ff5c05`
- After section SHA-256: `36c8f248f4e9eb433c78f35e9930cf6ada54610823df40b70cb5836493590d72`
- Unchanged prefix SHA-256: `c9a77120b26e216753cde2abd389627d540bdf6aac81b5d95c6c0919373dfd70`
- Unchanged build/export PDF SHA-256: `c2d1e82debdfc4612190f88d6bbd91ddcc8e7a229249b022d3dc93fb710a9c95`

Lecture 03: archive lines 345–571, 7,011 restored bytes, 16 active frames / 16 labels unchanged. Original final LF: absent, retained exactly.

- Before section SHA-256: `6a5633b079f7c3fd10261e3278323fe8f091e8d662f4c2a7ece211aedbb821d7`
- After section SHA-256: `877f08d06f0e610712d2168535eb650cba5c765e09322f04204fc25903ac91af`
- Unchanged prefix SHA-256: `48e55d5e6278996cb3278ed395d448e771a3f7d903e390492830e3281ed035b1`
- Unchanged build/export PDF SHA-256: `b1fb7b8dd233e761fdf212447144b7ff785a58222e7ca3f563225d8bf9dc0c15`

Lecture 04: archive lines 696–1848, 42,105 restored bytes, 33 active frames / 34 labels unchanged. Original final LF: present, retained exactly.

- Before section SHA-256: `7a8e4ad3444f3513fb51fe91d584eb91d285be9d3b14c0832b5b5ab7130d2791`
- After section SHA-256: `8a4f286867ea55b8acea12eddc9a924743a62a8c0b9984e97199b24ab0ab65ad`
- Unchanged prefix SHA-256: `9c54024491b13959442bc2237f2cb3d523b8f1e7e42fc108449820a940657bf7`
- Unchanged build/export PDF SHA-256: `2379df55d29b9d5e378fc307f80213af25ba589e0ea0b6ec1639ad4a143bcff3`


### Final package result

A fresh full byte comparison after the repairs finds exactly one complete,
byte-identical frozen archive in each of all 20 teaching lecture files. All
archive lines remain inactive comments (blank historical lines included); no
noncomment TeX follows any archive, and no percent-catcode reassignment precedes
one. There are no remaining preservation exceptions. The initial findings above
are retained as the decision history, not as outstanding failures.

The common configuration SHA-256 remains
`743e5d6cf1cd1678622115e055189842f267cbbf6d80fcfd6f862ccd4aee20aa`.
Only sections 02/03/04 inactive archives, their editorial preservation notes/
current section fingerprints, and this report were edited. Their mathematical
approvals require only the separate coordinator/reviewer fingerprint rebind;
review records and approval decisions were not edited by this auditor.
