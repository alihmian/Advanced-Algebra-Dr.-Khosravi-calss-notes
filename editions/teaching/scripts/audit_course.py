#!/usr/bin/env python3
"""Audit teaching-course structure and exact independent-review/export bindings.

Run with the bundled Python (pypdf is required). Writes only the selected JSON
report; a successful audit supplements, never replaces, mathematical/visual review.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from pypdf import PdfReader
from edition_status import configuration_sha, field

ROOT = Path(__file__).resolve().parent.parent

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None

def active_tex(path):
    # Strip unescaped TeX line comments, preserving explicit escaped percents.
    return '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0]
                     for line in path.read_text().splitlines())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', default='build/course-audit.json')
    parser.add_argument('--combined', action='store_true')
    args = parser.parse_args()
    issues, labels, references, lectures = [], [], [], []
    configuration = configuration_sha()
    cursor = 2  # combined cover is page 1, first lecture divider is page 2
    for n in range(1, 21):
        ident = f'{n:02d}'
        section = ROOT / f'sections/section{n}.tex'
        active = active_tex(section)
        editorial_path = ROOT / f'docs/editorial/{ident}.md'
        review_path = ROOT / f'docs/reviews/{ident}.md'
        editorial, review = editorial_path.read_text(), review_path.read_text()
        draft = ROOT / f'build/lecture-{ident}.pdf'
        output = ROOT / f'output/pdf/lecture-{ident}-teaching.pdf'
        frames = len(re.findall(r'\\begin\{frame\}', active))
        local_labels = re.findall(r'\\label\{([^}]+)\}', active)
        labels.extend(local_labels)
        refs = re.findall(r'\\(?:hyperlink|ref|pageref|autoref)\{(lec[^}]+)\}', active)
        refs += re.findall(r'\\hyperref\[(lec[^\]]+)\]', active)
        references.extend((ident, ref) for ref in refs)
        for label in local_labels:
            if not label.startswith(f'lec{ident}:'):
                issues.append(f'{ident}: label has wrong lecture prefix: {label}')
        ids = set(re.findall(r'L'+ident+r'-E\d+', section.read_text().split('% Frozen baseline',1)[0]))
        for issue_id in ids:
            if issue_id not in editorial:
                issues.append(f'{ident}: editorial marker absent from ledger: {issue_id}')
        for token in ('AMBIGUITY[', 'تأیید کاربر', 'خوانش موقت', 'در انتظار پاسخ'):
            if token in active:
                issues.append(f'{ident}: active pending-source notice: {token}')
        if field(editorial,'Status') != 'reviewed':
            issues.append(f'{ident}: editorial status is not reviewed')
        if field(review,'Status') != 'approved':
            issues.append(f'{ident}: independent review is not approved')
        author, reviewer = field(editorial,'Author'), field(review,'Reviewer agent')
        if not author or not reviewer or author == reviewer:
            issues.append(f'{ident}: distinct author/reviewer not recorded')
        for name,value in [('Section SHA-256',sha(section)),('PDF SHA-256',sha(draft)),
                           ('Configuration SHA-256',configuration)]:
            if not value or field(review,name) != value:
                issues.append(f'{ident}: {name} differs from approval')
        if sha(output) != sha(draft) or not output.is_file():
            issues.append(f'{ident}: exported PDF differs from approved draft')
        for suffix,source in [('editorial',editorial_path),('review',review_path)]:
            if sha(ROOT/f'output/records/{ident}-{suffix}.md') != sha(source):
                issues.append(f'{ident}: exported {suffix} record differs')
        pages = len(PdfReader(draft).pages) if draft.is_file() else None
        if pages != frames+2:
            issues.append(f'{ident}: PDF pages {pages} != frames {frames} + cover/divider')
        lectures.append(dict(lecture=ident,author=author,reviewer=reviewer,
            content_frames=frames,pdf_pages=pages,section_sha256=sha(section),
            pdf_sha256=sha(draft),editorial_sha256=sha(editorial_path),
            review_sha256=sha(review_path),labels=len(local_labels),
            combined_divider_page=cursor,combined_first_content_page=cursor+1,
            combined_last_page=cursor+frames))
        cursor += frames+1
    for label,count in Counter(labels).items():
        if count != 1:
            issues.append(f'duplicate active label ({count}): {label}')
    for ident,ref in references:
        if ref not in labels:
            issues.append(f'{ident}: missing course reference target: {ref}')
    inputs = re.findall(r'\\input\{sections/section(\d+)\.tex\}',active_tex(ROOT/'config/sections.tex'))
    if inputs != [str(n) for n in range(1,21)]:
        issues.append('combined sections list is not exactly lectures 01-20 in order')
    report = dict(status='passed' if not issues else 'failed',
        common_configuration_sha256=configuration,
        sections_list_sha256=sha(ROOT/'config/sections.tex'),
        expected_combined_pages=cursor-1,active_labels=len(labels),
        explicit_course_references=len(references),lectures=lectures,issues=issues,
        note='Structural/hash audit only; independent mathematical and visual evidence is in the review records.')
    if args.combined:
        combined=ROOT/'build/advanced-algebra-teaching.pdf'
        report['combined_pdf_sha256']=sha(combined)
        actual=len(PdfReader(combined).pages) if combined.is_file() else None
        report['combined_pdf_pages']=actual
        if actual != cursor-1:
            issues.append(f'combined page count {actual} != expected {cursor-1}')
        report['status']='passed' if not issues else 'failed'
    destination=ROOT/args.report
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(f'{report["status"]}: 20 lectures, {len(labels)} active labels, {len(references)} explicit references, expected combined pages {cursor-1}')
    for issue in issues:
        print(issue)
    raise SystemExit(bool(issues))

if __name__ == '__main__':
    main()
