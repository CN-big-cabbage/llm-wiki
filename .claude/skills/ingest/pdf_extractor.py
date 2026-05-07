#!/usr/bin/env python3
"""
PDF to Markdown extractor using pdfplumber.

Reconstructs heading hierarchy from font size metadata and filters
page headers/footers automatically. Skips table-of-contents pages.

Usage:
    python pdf_extractor.py input.pdf [output.md]
    (prints to stdout if output.md is omitted)
"""

import re
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("错误：未安装 pdfplumber。请执行：pip install pdfplumber", file=sys.stderr)
    sys.exit(1)


def analyze_font_sizes(pdf):
    """
    Scan all pages to build font-size → role mapping.

    Returns:
        role_map: dict mapping rounded font size (float) to role string
                  ('h1'|'h2'|'h3'|'h4'|'body'|'skip')
        body_size: the detected body font size
    """
    size_counts: dict[float, int] = {}
    for page in pdf.pages:
        for word in page.extract_words(extra_attrs=["size"]):
            s = round(word["size"], 1)
            size_counts[s] = size_counts.get(s, 0) + 1

    if not size_counts:
        return {}, 12.0

    body_size = max(size_counts, key=lambda s: size_counts[s])

    heading_sizes = sorted(
        [s for s in size_counts if s > body_size * 1.05],
        reverse=True,
    )

    role_map: dict[float, str] = {}
    for s in size_counts:
        if s <= body_size * 0.92:
            role_map[s] = "skip"
        else:
            role_map[s] = "body"

    for i, s in enumerate(heading_sizes):
        role_map[s] = ["h1", "h2", "h3", "h4"][min(i, 3)]

    return role_map, body_size


def get_role(size: float, role_map: dict) -> str:
    """Return the role for a font size using nearest-match lookup."""
    rounded = round(size, 1)
    if rounded in role_map:
        return role_map[rounded]
    nearest = min(role_map, key=lambda s: abs(s - rounded))
    return role_map[nearest]


def is_toc_page(text: str) -> bool:
    """Detect table-of-contents pages by dot-leader density."""
    if not text:
        return False
    return len(re.findall(r"(?:\.\s){4,}", text)) >= 3


def group_into_lines(words: list, y_tolerance: int = 3,
                     top_margin: float = 30.0) -> list:
    """
    Group pdfplumber word dicts into lines by vertical position.
    Words with top < top_margin are running page headers — skip them.
    """
    if not words:
        return []
    filtered = [w for w in words if w["top"] >= top_margin]
    if not filtered:
        return []
    lines, current_line = [], [filtered[0]]
    current_top = filtered[0]["top"]
    for word in filtered[1:]:
        if abs(word["top"] - current_top) <= y_tolerance:
            current_line.append(word)
        else:
            lines.append(sorted(current_line, key=lambda w: w["x0"]))
            current_line = [word]
            current_top = word["top"]
    lines.append(sorted(current_line, key=lambda w: w["x0"]))
    return lines


def line_to_markdown(line: list, role_map: dict) -> str | None:
    """
    Convert a list of word dicts (one line) to a Markdown string.
    Returns None if the line should be omitted (e.g. footer/header).
    """
    if not line:
        return None

    max_size = max(round(w["size"], 1) for w in line)
    role = get_role(max_size, role_map)

    if role == "skip":
        return None

    text = " ".join(w["text"] for w in line).strip()
    if not text:
        return None

    prefix = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### "}.get(role, "")
    return prefix + text


def extract_pdf(pdf_path: str, output_path: str | None = None) -> str:
    """
    Extract PDF to Markdown with heading structure and footer filtering.

    Args:
        pdf_path: path to input PDF
        output_path: path to write .md output; prints to stdout if None

    Returns:
        The generated Markdown string.
    """
    with pdfplumber.open(pdf_path) as pdf:
        role_map, _ = analyze_font_sizes(pdf)

        page_blocks = []
        for page in pdf.pages:
            raw_text = page.extract_text() or ""
            if is_toc_page(raw_text):
                continue

            words = page.extract_words(extra_attrs=["size"])
            if not words:
                continue

            md_lines = []
            for line in group_into_lines(words):
                md = line_to_markdown(line, role_map)
                if md:
                    md_lines.append(md)

            if md_lines:
                page_blocks.append("\n".join(md_lines))

    markdown = "\n\n".join(page_blocks)

    if output_path:
        Path(output_path).write_text(markdown, encoding="utf-8")
        line_count = markdown.count("\n") + 1
        size_kb = round(len(markdown.encode("utf-8")) / 1024, 1)
        print(f"写入：{output_path}（{line_count} 行，{size_kb} KB）")
    else:
        print(markdown)

    return markdown


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python pdf_extractor.py <input.pdf> [output.md]", file=sys.stderr)
        sys.exit(1)

    try:
        extract_pdf(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    except Exception as exc:
        print(f"错误：{exc}", file=sys.stderr)
        sys.exit(1)
