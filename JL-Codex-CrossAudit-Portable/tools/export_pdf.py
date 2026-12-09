#!/usr/bin/env python3
"""Export a finished report (Markdown) to a PDF with one fixed layout.
Version V2.4; standard library only.

Usage (from the project root):
  .\\runtime\\python.exe tools\\export_pdf.py <document.md> <output.pdf>

Layout: A4 landscape, the same fonts, colours, table style, running header
and page numbers for every report. Rendering uses Microsoft Edge (or Google
Chrome) in headless mode, which is installed on standard Windows computers.
Set the environment variable JL_PDF_BROWSER to a browser path to override.

Exit code 0 = PDF written and checked; 1 = export failed; 2 = input error.
Writes temporary files only under the system temporary folder.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VERSION = "V2.4"

CSS = """
@page {
  size: A4 landscape;
  margin: 16mm 14mm 16mm 14mm;
  @top-left { content: "JL INSURANCE LIMITED"; font: 600 8pt 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif; color: #0f5c57; }
  @top-right { content: "__TITLE__"; font: 8pt 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif; color: #6b7280; }
  @bottom-left { content: "__REF__"; font: 8pt 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif; color: #6b7280; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font: 8pt 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif; color: #6b7280; }
}
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif; font-size: 9.5pt; line-height: 1.45; color: #1f2937; margin: 0; }
h1 { font-size: 19pt; color: #0f2a3d; margin: 0 0 8px; line-height: 1.2; }
h2 { font-size: 13pt; color: #0f5c57; margin: 16px 0 6px; padding-bottom: 3px; border-bottom: 1.5px solid #0f5c57; break-after: avoid; }
h3 { font-size: 11pt; color: #0f2a3d; margin: 12px 0 4px; break-after: avoid; }
h4 { font-size: 10pt; margin: 10px 0 4px; break-after: avoid; }
p { margin: 3px 0 6px; }
ul, ol { margin: 3px 0 7px 0; padding-left: 18px; }
li { margin: 1px 0 3px; }
code { font-family: Consolas, 'Courier New', monospace; font-size: 8.5pt; background: #f1f5f9; padding: 0 2px; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 8.5pt; page-break-inside: auto; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: #0f5c57; color: #ffffff; text-align: left; font-weight: 600; padding: 4px 6px; border: 1px solid #0f5c57; vertical-align: top; }
td { padding: 4px 6px; border: 1px solid #d1d5db; vertical-align: top; overflow-wrap: anywhere; }
tbody tr:nth-child(even) td { background: #f4f8f8; }
hr { border: 0; border-top: 1px solid #d1d5db; margin: 10px 0; }
"""


def inline(text: str) -> str:
    """Escape HTML, then apply **bold**, *italic*, `code` and <br>."""
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append("<code>" + html.escape(part[1:-1]) + "</code>")
            continue
        s = html.escape(part)
        s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s, flags=re.I)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        out.append(s)
    return "".join(out)


def is_table_sep(line: str) -> bool:
    return bool(re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?", line.strip()))


def split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def markdown_to_html(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i, n = 0, len(lines)
    para: list[str] = []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + "<br>".join(inline(x) for x in para) + "</p>")
            para = []

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush_para()
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            flush_para()
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", stripped):
            flush_para()
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < n and is_table_sep(lines[i + 1]):
            flush_para()
            head = split_row(stripped)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            t = ["<table><thead><tr>"] + [f"<th>{inline(h)}</th>" for h in head] + ["</tr></thead><tbody>"]
            for r in rows:
                r = (r + [""] * len(head))[:len(head)]
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        if re.match(r"^\s*([-*+])\s+", line) or re.match(r"^\s*\d+[.)]\s+", line):
            flush_para()
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            tag = "ol" if ordered else "ul"
            items = []
            while i < n and (re.match(r"^\s*([-*+])\s+", lines[i]) or re.match(r"^\s*\d+[.)]\s+", lines[i])
                             or (lines[i].startswith("  ") and lines[i].strip() and items)):
                cur = lines[i]
                item = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", cur)
                if not re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", cur):
                    items[-1] += "<br>" + inline(cur.strip())
                else:
                    items.append(inline(item))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{x}</li>" for x in items) + f"</{tag}>")
            continue
        para.append(stripped)
        i += 1
    flush_para()
    return "\n".join(out)


def css_string(text: str) -> str:
    """Make text safe inside a CSS "..." string."""
    text = " ".join(text.split())[:120]
    return text.replace("\\", "\\\\").replace('"', '\\"')


def find_browser() -> str | None:
    env = os.environ.get("JL_PDF_BROWSER")
    if env and Path(env).exists():
        return env
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    local = os.environ.get("LOCALAPPDATA", "")
    for c in (rf"{pf86}\Microsoft\Edge\Application\msedge.exe", rf"{pf}\Microsoft\Edge\Application\msedge.exe",
              rf"{pf}\Google\Chrome\Application\chrome.exe", rf"{pf86}\Google\Chrome\Application\chrome.exe",
              rf"{local}\Google\Chrome\Application\chrome.exe"):
        if c and Path(c).exists():
            return c
    return shutil.which("msedge") or shutil.which("chrome")


def count_pages(pdf: bytes) -> int:
    return len(re.findall(rb"/Type\s*/Page(?!s)", pdf))


def export(md_path: Path, pdf_path: Path) -> int:
    try:
        md = md_path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        print(f"input error: cannot read {md_path}: {type(exc).__name__}")
        return 2
    if pdf_path.exists():
        print(f"refused: {pdf_path} already exists; previous reports are never overwritten")
        return 2
    browser = find_browser()
    if not browser:
        print("export failed: Microsoft Edge or Google Chrome not found (set JL_PDF_BROWSER)")
        return 1
    body = markdown_to_html(md)
    m_title = re.search(r"^#\s+(.+)$", md, re.M)
    doc_title = re.sub(r"[*`]", "", m_title.group(1)).strip() if m_title else md_path.stem
    short_title = doc_title.split("—")[-1].strip() if "—" in doc_title else doc_title
    m_ref = re.search(r"Audit reference\W*([A-Za-z0-9][A-Za-z0-9._\-]+)", md)
    doc_ref = m_ref.group(1) if m_ref else ""
    css = CSS.replace("__TITLE__", css_string(short_title.upper())).replace("__REF__", css_string(doc_ref))
    page = f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(doc_title)}</title><style>{css}</style></head><body>{body}</body></html>"
    work = Path(tempfile.mkdtemp(prefix="jl-pdf-"))
    try:
        html_file = work / "report.html"
        html_file.write_text(page, encoding="utf-8")
        tmp_pdf = work / "report.pdf"
        cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               "--disable-extensions", f"--user-data-dir={work / 'profile'}", "--no-pdf-header-footer",
               "--print-to-pdf-no-header", f"--print-to-pdf={tmp_pdf}", html_file.as_uri()]
        try:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        except subprocess.TimeoutExpired:
            print("export failed: browser did not finish within 120 seconds")
            return 1
        if not tmp_pdf.exists() or tmp_pdf.stat().st_size < 1000:
            print("export failed: browser produced no PDF")
            return 1
        data = tmp_pdf.read_bytes()
        if not data.startswith(b"%PDF"):
            print("export failed: output is not a PDF")
            return 1
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tmp_pdf, pdf_path)
        print(f"OK: {pdf_path} written; {len(data):,} bytes; about {count_pages(data)} page(s); A4 landscape; exporter {VERSION}")
        return 0
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    return export(Path(sys.argv[1]), Path(sys.argv[2]))


if __name__ == "__main__":
    raise SystemExit(main())
