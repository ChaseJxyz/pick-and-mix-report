"""Markdown-to-LaTeX compiler using templates from the templates/ directory."""

from __future__ import annotations

from pathlib import Path
import re

LATEX_ESCAPE_MAP = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}
LATEX_ESCAPE_RE = re.compile(r"([\\{}&%$#_~^])")

INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
INLINE_TOKEN_RE = re.compile(
    r"\[([^\]]+)\]\(([^)\s]+)\)"
    r"|\*\*(.+?)\*\*"
    r"|__(.+?)__"
    r"|\*([^*\n]+?)\*"
    r"|(?<!\w)_([^_\n]+?)_(?!\w)"
)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)\s*([A-Za-z0-9_+-]*)\s*$")
HR_RE = re.compile(r"^\s*(?:-\s*){3,}$|^\s*(?:\*\s*){3,}$|^\s*(?:_\s*){3,}$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
BLOCKQUOTE_RE = re.compile(r"^\s*>\s?(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?(?:\s*\|\s*:?-{3,}:?)*\s*\|?\s*$")

SAFE_LISTINGS_LANGUAGES = {
    "bash": "Bash",
    "sh": "Bash",
    "shell": "Bash",
    "c": "C",
    "cpp": "C++",
    "c++": "C++",
    "html": "HTML",
    "java": "Java",
    "perl": "Perl",
    "php": "PHP",
    "python": "Python",
    "py": "Python",
    "ruby": "Ruby",
    "sql": "SQL",
    "xml": "XML",
}


def escape_latex(text: str) -> str:
    """Escape LaTeX special characters in plain text."""
    return LATEX_ESCAPE_RE.sub(lambda m: LATEX_ESCAPE_MAP[m.group(1)], text)


def _escape_url(url: str) -> str:
    """Escape characters that break \\href{url}{label}."""
    return url.replace("\\", r"\textbackslash{}").replace("%", r"\%").replace("#", r"\#")


def _convert_non_code_inline(text: str) -> str:
    """Convert links, bold, and italic spans in text that contains no inline code."""
    parts: list[str] = []
    last_end = 0

    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > last_end:
            parts.append(escape_latex(text[last_end : match.start()]))

        link_label, link_url, bold_star, bold_under, italic_star, italic_under = match.groups()
        if link_label is not None and link_url is not None:
            parts.append(rf"\href{{{_escape_url(link_url)}}}{{{_convert_non_code_inline(link_label)}}}")
        elif bold_star is not None:
            parts.append(rf"\textbf{{{_convert_non_code_inline(bold_star)}}}")
        elif bold_under is not None:
            parts.append(rf"\textbf{{{_convert_non_code_inline(bold_under)}}}")
        elif italic_star is not None:
            parts.append(rf"\textit{{{_convert_non_code_inline(italic_star)}}}")
        elif italic_under is not None:
            parts.append(rf"\textit{{{_convert_non_code_inline(italic_under)}}}")

        last_end = match.end()

    if last_end < len(text):
        parts.append(escape_latex(text[last_end:]))

    return "".join(parts)


def convert_inline(text: str) -> str:
    """Convert inline Markdown formatting (code, links, bold, italic) to LaTeX."""
    parts: list[str] = []
    last_end = 0

    for match in INLINE_CODE_RE.finditer(text):
        if match.start() > last_end:
            parts.append(_convert_non_code_inline(text[last_end : match.start()]))
        code_text = escape_latex(match.group(1))
        parts.append(rf"\texttt{{{code_text}}}")
        last_end = match.end()

    if last_end < len(text):
        parts.append(_convert_non_code_inline(text[last_end:]))

    return "".join(parts)


def _split_table_row(line: str) -> list[str]:
    """Split a Markdown pipe-table row into cell strings."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _table_alignments(sep_line: str, num_cols: int) -> str:
    """Compute LaTeX tabular column alignment string (l/c/r) from separator row."""
    cells = _split_table_row(sep_line)
    aligns: list[str] = []
    for idx in range(num_cols):
        cell = cells[idx] if idx < len(cells) else "---"
        left = cell.startswith(":")
        right = cell.endswith(":")
        if left and right:
            aligns.append("c")
        elif right:
            aligns.append("r")
        else:
            aligns.append("l")
    return "".join(aligns)


def _heading_command(level: int, title: str) -> str:
    """Map Markdown heading level (1-6) to a LaTeX sectioning command."""
    commands = {
        1: "section",
        2: "subsection",
        3: "subsubsection",
        4: "paragraph",
        5: "subparagraph",
        6: "subparagraph",
    }
    cmd = commands.get(level, "subparagraph")
    return rf"\{cmd}{{{convert_inline(title)}}}"


def markdown_to_latex_body(markdown_text: str) -> str:
    """Convert a Markdown document string into a LaTeX body string."""
    lines = markdown_text.splitlines()
    out: list[str] = []
    list_stack: list[tuple[str, int]] = []
    para_buffer: list[str] = []

    def flush_paragraph() -> None:
        if para_buffer:
            joined = " ".join(line.strip() for line in para_buffer)
            out.append(convert_inline(joined))
            out.append("")
            para_buffer.clear()

    def close_lists(target_indent: int = -1, target_kind: str | None = None) -> None:
        while list_stack:
            top_kind, top_indent = list_stack[-1]
            if top_indent > target_indent or (
                top_indent == target_indent and target_kind is not None and top_kind != target_kind
            ):
                list_stack.pop()
                out.append(rf"\end{{{top_kind}}}")
            else:
                break
        if not list_stack and out and out[-1] != "":
            out.append("")

    i = 0
    total = len(lines)
    while i < total:
        line = lines[i]

        # 1. Fenced code block
        fence_match = FENCE_RE.match(line)
        if fence_match:
            flush_paragraph()
            close_lists()
            fence_marker = fence_match.group(1)
            lang = fence_match.group(2).lower()
            mapped_lang = SAFE_LISTINGS_LANGUAGES.get(lang)
            if mapped_lang:
                out.append(rf"\begin{{lstlisting}}[language={mapped_lang}]")
            else:
                out.append(r"\begin{lstlisting}")
            i += 1
            while i < total and not lines[i].lstrip().startswith(fence_marker):
                out.append(lines[i])
                i += 1
            out.append(r"\end{lstlisting}")
            out.append("")
            i += 1
            continue

        # 2. Blank line
        if not line.strip():
            flush_paragraph()
            # Peek ahead: keep list open if next non-empty line is another list item
            j = i + 1
            while j < total and not lines[j].strip():
                j += 1
            if j >= total or not (UL_RE.match(lines[j]) or OL_RE.match(lines[j])):
                close_lists()
            i += 1
            continue

        # 3. Heading
        heading_match = HEADING_RE.match(line)
        if heading_match:
            flush_paragraph()
            close_lists()
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            out.append(_heading_command(level, title))
            out.append("")
            i += 1
            continue

        # 4. Horizontal rule
        if HR_RE.match(line):
            flush_paragraph()
            close_lists()
            out.append(r"\noindent\rule{\textwidth}{0.4pt}")
            out.append("")
            i += 1
            continue

        # 5. Markdown pipe table
        if (
            "|" in line
            and i + 1 < total
            and "|" in lines[i + 1]
            and TABLE_SEP_RE.match(lines[i + 1])
        ):
            flush_paragraph()
            close_lists()
            headers = _split_table_row(line)
            aligns = _table_alignments(lines[i + 1], len(headers))
            out.append(r"\begin{center}")
            out.append(rf"\begin{{tabular}}{{{aligns}}}")
            out.append(r"\toprule")
            out.append(" & ".join(rf"\textbf{{{convert_inline(h)}}}" for h in headers) + r" \\")
            out.append(r"\midrule")
            i += 2
            while i < total and lines[i].strip() and "|" in lines[i]:
                row_cells = _split_table_row(lines[i])
                padded = [row_cells[c] if c < len(row_cells) else "" for c in range(len(headers))]
                out.append(" & ".join(convert_inline(cell) for cell in padded) + r" \\")
                i += 1
            out.append(r"\bottomrule")
            out.append(r"\end{tabular}")
            out.append(r"\end{center}")
            out.append("")
            continue

        # 6. Blockquote
        quote_match = BLOCKQUOTE_RE.match(line)
        if quote_match:
            flush_paragraph()
            close_lists()
            quote_lines: list[str] = []
            while i < total:
                qm = BLOCKQUOTE_RE.match(lines[i])
                if not qm:
                    break
                quote_lines.append(convert_inline(qm.group(1)))
                i += 1
            out.append(r"\begin{quote}")
            out.extend(quote_lines)
            out.append(r"\end{quote}")
            out.append("")
            continue

        # 7. Unordered or ordered list item
        ul_match = UL_RE.match(line)
        ol_match = OL_RE.match(line)
        if ul_match or ol_match:
            flush_paragraph()
            if ul_match:
                kind = "itemize"
                indent = len(ul_match.group(1).expandtabs(4))
                item_text = ul_match.group(2)
            else:
                assert ol_match is not None
                kind = "enumerate"
                indent = len(ol_match.group(1).expandtabs(4))
                item_text = ol_match.group(2)

            close_lists(target_indent=indent, target_kind=kind)
            if not list_stack or list_stack[-1][1] < indent:
                list_stack.append((kind, indent))
                out.append(rf"\begin{{{kind}}}")

            out.append(rf"    \item {convert_inline(item_text)}")
            i += 1
            continue

        # 8. List continuation line or normal paragraph text
        if list_stack and line.startswith((" ", "\t")):
            out[-1] = f"{out[-1]} {convert_inline(line.strip())}"
            i += 1
            continue

        if list_stack:
            close_lists()

        para_buffer.append(line)
        i += 1

    flush_paragraph()
    close_lists()
    return "\n".join(out).strip() + "\n"


def _apply_template_metadata(template_text: str, metadata: dict[str, str]) -> str:
    """Substitute {{KEY}} placeholders in LaTeX templates with safely escaped values."""
    result = template_text
    for key, value in metadata.items():
        placeholder = f"{{{{{key}}}}}"
        # Allow explicit LaTeX macro like \today in DATE without escaping backslash
        replacement = value if key == "DATE" and value.startswith("\\") else escape_latex(value)
        result = result.replace(placeholder, replacement)
    return result


def compile_markdown_to_latex(
    markdown_text: str,
    header_path: Path,
    footer_path: Path,
    metadata: dict[str, str] | None = None,
) -> str:
    """Compile a Markdown report into a full LaTeX document using header/footer templates."""
    if not header_path.is_file():
        raise FileNotFoundError(f"LaTeX header template not found: {header_path}")
    if not footer_path.is_file():
        raise FileNotFoundError(f"LaTeX footer template not found: {footer_path}")

    defaults = {
        "TITLE": "Vulnerability Assessment Report",
        "AUTHOR": "Security Assessment Team",
        "CLIENT": "Target Organization",
        "DATE": r"\today",
    }
    if metadata:
        for k, v in metadata.items():
            if v.strip():
                defaults[k] = v.strip()

    header = _apply_template_metadata(header_path.read_text(encoding="utf-8"), defaults)
    footer = _apply_template_metadata(footer_path.read_text(encoding="utf-8"), defaults)
    body = markdown_to_latex_body(markdown_text)

    return f"{header.rstrip()}\n\n{body.strip()}\n\n{footer.lstrip()}"
