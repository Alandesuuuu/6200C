#!/usr/bin/env python3
"""Check a finished report's section headings and standard table headers
against its template. Version V2.4; standard library only.

Usage (from the project root):
  .\\runtime\\python.exe tools\\check_report_format.py <template.md> <report.md>

Checks:
  1. Every "## " section heading in the template appears in the report, in the
     same order, with the same text.
  2. Every standard table in the template appears in the report with the same
     column names in the same order. Extra supporting tables are allowed.
Exit code 0 = no differences; 1 = differences found; 2 = input error.
The check covers structure only, not whether the content is correct.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def _clean(text: str) -> str:
    return " ".join(text.replace("**", "").split())


def headings(lines: list[str]) -> list[str]:
    return [_clean(line[3:]) for line in lines if line.startswith("## ")]


def table_headers(lines: list[str]) -> list[tuple[str, ...]]:
    found = []
    for i in range(len(lines) - 1):
        head, sep = lines[i].strip(), lines[i + 1].strip()
        if head.startswith("|") and re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?", sep):
            cells = tuple(_clean(c) for c in head.strip("|").split("|"))
            found.append(cells)
    return found


def compare(template_text: str, report_text: str) -> list[str]:
    t_lines, r_lines = template_text.splitlines(), report_text.splitlines()
    problems = []

    t_heads, r_heads = headings(t_lines), headings(r_lines)
    pos = 0
    for h in t_heads:
        if h in r_heads[pos:]:
            pos = r_heads.index(h, pos) + 1
        elif h in r_heads:
            problems.append(f"heading out of order: '## {h}'")
        else:
            problems.append(f"heading missing or renamed: '## {h}'")

    r_tables = table_headers(r_lines)
    for cells in table_headers(t_lines):
        if cells not in r_tables:
            problems.append("table header missing or changed: | " + " | ".join(cells) + " |")
    return problems


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    try:
        template = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
        report = Path(sys.argv[2]).read_text(encoding="utf-8-sig")
    except OSError as exc:
        print(f"input error: {type(exc).__name__}: {exc}")
        return 2
    problems = compare(template, report)
    if not problems:
        print("OK: all template headings and standard table headers are present and in order.")
        return 0
    print(f"{len(problems)} difference(s) found:")
    for p in problems:
        print("- " + p)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
