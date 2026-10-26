#!/usr/bin/env python3
"""Inspect review fingerprints; export only independently approved exact drafts."""

import argparse
import hashlib
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent.parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"


def configuration_sha():
    digest = hashlib.sha256()
    for name in ["main.tex", "config/preamble.tex", "config/palette.tex"]:
        digest.update(name.encode() + b"\0" + (ROOT / name).read_bytes() + b"\0")
    return digest.hexdigest()


def field(text, name):
    match = re.search(r"^- " + re.escape(name) + r":\s*`([^`]+)`", text, re.M)
    return match.group(1) if match else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lectures", nargs="*", type=int)
    parser.add_argument("--fingerprint", action="store_true")
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args()
    numbers = args.lectures or list(range(1, 21))
    if any(n < 1 or n > 20 for n in numbers):
        parser.error("lectures must be between 1 and 20")
    common_sha = configuration_sha()
    failures = []
    for number in numbers:
        ident = f"{number:02d}"
        section = ROOT / f"sections/section{number}.tex"
        pdf = ROOT / f"build/lecture-{ident}.pdf"
        review_path = ROOT / f"docs/reviews/{ident}.md"
        editorial_path = ROOT / f"docs/editorial/{ident}.md"
        review = review_path.read_text()
        editorial = editorial_path.read_text()
        actual = {"Section SHA-256": sha(section), "PDF SHA-256": sha(pdf),
                  "Configuration SHA-256": common_sha}
        if args.fingerprint:
            print(f"Lecture {ident}")
            for name, value in actual.items():
                print(f"- {name}: `{value}`")
            continue
        issues = []
        if field(review, "Status") != "approved":
            issues.append("review not approved")
        for name, value in actual.items():
            if value == "missing" or field(review, name) != value:
                issues.append(f"{name} absent/mismatched")
        author = field(editorial, "Author")
        reviewer = field(review, "Reviewer agent")
        if not author or not reviewer or author == reviewer:
            issues.append("distinct author/reviewer identity not recorded")
        if issues:
            print(f"{ident}: " + "; ".join(issues))
            failures.append(ident)
            continue
        if args.export:
            output = ROOT / f"output/pdf/lecture-{ident}-teaching.pdf"
            records = ROOT / "output/records"
            output.parent.mkdir(parents=True, exist_ok=True)
            records.mkdir(parents=True, exist_ok=True)
            shutil.copy2(pdf, output)
            shutil.copy2(editorial_path, records / f"{ident}-editorial.md")
            shutil.copy2(review_path, records / f"{ident}-review.md")
            print(f"{ident}: approved exact draft exported to {output.relative_to(ROOT)}")
        else:
            print(f"{ident}: approved exact draft; export eligible")
    if failures and args.export:
        parser.exit(1, "No export performed for unapproved/mismatched lectures: " + ", ".join(failures) + "\n")


if __name__ == "__main__":
    main()
