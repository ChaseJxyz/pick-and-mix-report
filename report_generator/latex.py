"""Markdown-to-LaTeX compiler using templates from the templates/ directory."""

from __future__ import annotations

from pathlib import Path
import re

from .markdown_sections import (
    Section,
    parse_markdown_sections,
    render_markdown,
    subtree_end_index,
)
from .pentest import (
    extract_findings_info,
    is_pentest_document,
    normalize_severity,
    populate_glossary,
    populate_pentest_summaries,
)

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
STANDALONE_IMAGE_RE = re.compile(
    r'^\s*!\[([^\]]*)\]\(([^)\n]+?)(?:\s+"([^"]*)")?\)\s*$'
)
INLINE_TOKEN_RE = re.compile(
    r'!\[([^\]]*)\]\(([^)\n]+?)(?:\s+"([^"]*)")?\)'
    r"|\[([^\]]+)\]\(([^)\s]+)\)"
    r"|\*\*(.+?)\*\*"
    r"|__(.+?)__"
    r"|\*([^*\n]+?)\*"
    r"|(?<!\w)_([^_\n]+?)_(?!\w)"
)
ILLUSTRATION_KEYWORDS = ("chart", "table", "graph")

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)\s*([A-Za-z0-9_+-]*)\s*$")
HR_RE = re.compile(r"^\s*(?:-\s*){3,}$|^\s*(?:\*\s*){3,}$|^\s*(?:_\s*){3,}$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
BLOCKQUOTE_RE = re.compile(r"^\s*>\s?(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?(?:\s*\|\s*:?-{3,}:?)*\s*\|?\s*$")
SEVERITY_LINE_RE = re.compile(
    r"^\s*[-*+]\s+\*{0,2}Severity:?\*{0,2}:?\s*(.+?)\s*$",
    re.IGNORECASE,
)
SEVERITY_KEYWORD_RE = re.compile(
    r"\b(critical|high|medium|low|informational|info)\b",
    re.IGNORECASE,
)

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


def _clean_image_path(raw_path: str) -> str:
    """Normalize Markdown image target (strip optional surrounding angle brackets)."""
    cleaned = raw_path.strip()
    if cleaned.startswith("<") and cleaned.endswith(">"):
        cleaned = cleaned[1:-1].strip()
    return cleaned


def _format_includegraphics_path(image_path: str) -> str:
    """Format an image file path for \\includegraphics without escaping underscores."""
    if " " in image_path:
        return f'"{image_path}"'
    return image_path


def _is_illustration_image(alt_text: str, image_path: str) -> bool:
    """Return True if the image name or caption contains chart, table, or graph."""
    filename = Path(image_path).name.lower()
    alt_lower = alt_text.lower()
    return any(kw in filename or kw in alt_lower for kw in ILLUSTRATION_KEYWORDS)


def _illustration_display_name(alt_text: str, image_path: str) -> str:
    """Return a readable title for a List of Illustrations entry."""
    if alt_text.strip():
        return alt_text.strip()
    return Path(image_path).stem.replace("_", " ").replace("-", " ").title()


def _convert_non_code_inline(
    text: str,
    illustrations: list[tuple[str, str, str]] | None = None,
) -> str:
    """Convert images, links, bold, and italic spans in text without inline code."""
    parts: list[str] = []
    last_end = 0

    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > last_end:
            parts.append(escape_latex(text[last_end : match.start()]))

        (
            img_alt,
            img_path,
            _img_title,
            link_label,
            link_url,
            bold_star,
            bold_under,
            italic_star,
            italic_under,
        ) = match.groups()

        if img_path is not None:
            clean_path = _clean_image_path(img_path)
            alt_str = img_alt or ""
            gfx = rf"\includegraphics[width=0.8\textwidth,keepaspectratio]{{{_format_includegraphics_path(clean_path)}}}"
            if illustrations is not None and _is_illustration_image(alt_str, clean_path):
                label_id = f"ill:{len(illustrations) + 1}"
                display = _illustration_display_name(alt_str, clean_path)
                illustrations.append((label_id, display, clean_path))
                parts.append(rf"\phantomsection\label{{{label_id}}}{gfx}")
            else:
                parts.append(gfx)
        elif link_label is not None and link_url is not None:
            parts.append(
                rf"\href{{{_escape_url(link_url)}}}{{{_convert_non_code_inline(link_label, illustrations)}}}"
            )
        elif bold_star is not None:
            parts.append(rf"\textbf{{{_convert_non_code_inline(bold_star, illustrations)}}}")
        elif bold_under is not None:
            parts.append(rf"\textbf{{{_convert_non_code_inline(bold_under, illustrations)}}}")
        elif italic_star is not None:
            parts.append(rf"\textit{{{_convert_non_code_inline(italic_star, illustrations)}}}")
        elif italic_under is not None:
            parts.append(rf"\textit{{{_convert_non_code_inline(italic_under, illustrations)}}}")

        last_end = match.end()

    if last_end < len(text):
        parts.append(escape_latex(text[last_end:]))

    return "".join(parts)


def convert_inline(
    text: str,
    illustrations: list[tuple[str, str, str]] | None = None,
) -> str:
    """Convert inline Markdown formatting (code, images, links, bold, italic) to LaTeX."""
    parts: list[str] = []
    last_end = 0

    for match in INLINE_CODE_RE.finditer(text):
        if match.start() > last_end:
            parts.append(_convert_non_code_inline(text[last_end : match.start()], illustrations))
        code_text = escape_latex(match.group(1))
        parts.append(rf"\texttt{{{code_text}}}")
        last_end = match.end()

    if last_end < len(text):
        parts.append(_convert_non_code_inline(text[last_end:], illustrations))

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


def _normalize_severity(raw_value: str) -> str | None:
    """Normalize a severity field value into a canonical lowercase bucket name."""
    cleaned = raw_value.strip().strip("`*_[] ")
    if not cleaned or "todo" in cleaned.lower():
        return None

    leading_match = re.match(
        r"^(critical|high|medium|low|informational|info)\b",
        cleaned,
        re.IGNORECASE,
    )
    if leading_match:
        key = leading_match.group(1).lower()
        return "informational" if key == "info" else key

    matches = {
        ("informational" if m.lower() == "info" else m.lower())
        for m in SEVERITY_KEYWORD_RE.findall(cleaned)
    }
    if len(matches) == 1:
        return next(iter(matches))
    return None


def extract_vulnerabilities_by_severity(markdown_text: str) -> dict[str, list[str]]:
    """Scan Markdown sections for h2 vulnerabilities with a 'Risk Evaluation' or 'Risk Level' severity.

    Looks for '- **Severity:** <level>' inside each vulnerability's '### Risk Evaluation'
    (or legacy '### Risk Level') subsection and groups vulnerability names by severity level.
    """
    doc = parse_markdown_sections(markdown_text)
    by_severity: dict[str, list[str]] = {}
    current_h1: str | None = None
    current_vuln_title: str | None = None

    for sec in doc.sections:
        if sec.level == 1:
            current_h1 = sec.title.strip().lower()
            current_vuln_title = None
        elif sec.level == 2:
            if current_h1 not in ("risk assessment", "recommendations"):
                current_vuln_title = sec.title.strip()
            else:
                current_vuln_title = None
        elif sec.level == 3 and current_vuln_title is not None:
            if sec.title.strip().lower() in ("risk evaluation", "risk level"):
                for line in sec.body.splitlines():
                    match = SEVERITY_LINE_RE.match(line)
                    if match:
                        severity = _normalize_severity(match.group(1))
                        if severity:
                            bucket = by_severity.setdefault(severity, [])
                            if current_vuln_title not in bucket:
                                bucket.append(current_vuln_title)
                        break

    return by_severity


def _build_risk_assessment_table(
    by_severity: dict[str, list[str]],
    unrated: list[str] | None = None,
) -> str:
    """Build a Markdown table summarizing vulnerabilities by severity level."""
    rows = [
        "| Severity | Count | Vulnerabilities |",
        "| :--- | :--- | :--- |",
    ]
    for label, key in [("Critical", "critical"), ("High", "high"), ("Medium", "medium"), ("Low", "low")]:
        names = by_severity.get(key, [])
        joined = ", ".join(names) if names else "None"
        rows.append(f"| {label} | {len(names)} | {joined} |")

    if unrated:
        rows.append(f"| Pending Triage | {len(unrated)} | {', '.join(unrated)} |")

    return "\n".join(rows)


def _strip_existing_risk_table(body: str) -> str:
    """Remove an auto-generated '| Severity | Count |' table from Risk Assessment body."""
    lines = body.splitlines()
    result: list[str] = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("| Severity | Count |"):
            i += 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                i += 1
            continue
        result.append(lines[i])
        i += 1
    return "\n".join(result).strip("\n")


def populate_risk_assessment(markdown_text: str) -> str:
    """Populate '# Risk Assessment' table (or legacy h2 severity sections) from severities."""
    doc = parse_markdown_sections(markdown_text)
    risk_idx = next(
        (
            idx
            for idx, sec in enumerate(doc.sections)
            if sec.level == 1 and sec.title.strip().lower() == "risk assessment"
        ),
        None,
    )
    if risk_idx is None:
        return markdown_text

    by_severity = extract_vulnerabilities_by_severity(markdown_text)
    findings = extract_findings_info(doc)
    unrated = [f.title for f in findings if f.severity is None]

    risk_end = subtree_end_index(doc.sections, risk_idx)
    legacy_h2_indices = [
        idx
        for idx in range(risk_idx + 1, risk_end)
        if doc.sections[idx].level == 2 and SEVERITY_KEYWORD_RE.search(doc.sections[idx].title)
    ]

    # Table format (current default)
    if not legacy_h2_indices:
        if not by_severity and not unrated:
            return markdown_text
        table_md = _build_risk_assessment_table(by_severity, unrated=unrated)
        risk_sec = doc.sections[risk_idx]
        cleaned_body = _strip_existing_risk_table(risk_sec.body)
        new_body = f"{table_md}\n\n{cleaned_body}" if cleaned_body else table_md
        if new_body == risk_sec.body:
            return markdown_text
        doc.sections[risk_idx] = Section(level=risk_sec.level, title=risk_sec.title, body=new_body)
        return render_markdown(doc)

    # Legacy h2-section format fallback
    if not by_severity:
        return markdown_text

    updated = False
    for idx in legacy_h2_indices:
        sec = doc.sections[idx]
        title_match = SEVERITY_KEYWORD_RE.search(sec.title)
        if not title_match:
            continue

        severity_key = title_match.group(1).lower()
        if severity_key == "info":
            severity_key = "informational"

        vulns = by_severity.get(severity_key, [])
        if not vulns:
            continue

        existing_items = {
            re.sub(r"^\s*[-*+]\s+", "", line).strip().lower()
            for line in sec.body.splitlines()
            if line.strip()
        }
        new_bullets = [f"- {name}" for name in vulns if name.lower() not in existing_items]
        if not new_bullets:
            continue

        body_clean = sec.body.strip("\n")
        added_block = "\n".join(new_bullets)
        if not body_clean:
            new_body = added_block
        elif UL_RE.match(body_clean.splitlines()[-1]):
            new_body = f"{body_clean}\n{added_block}"
        else:
            new_body = f"{body_clean}\n\n{added_block}"
        doc.sections[idx] = Section(level=sec.level, title=sec.title, body=new_body)
        updated = True

    return render_markdown(doc) if updated else markdown_text


def _prepare_report_markdown(markdown_text: str) -> str:
    """Populate Risk Assessment, pentest summaries, and glossary before LaTeX conversion."""
    populated = populate_risk_assessment(markdown_text)
    doc = parse_markdown_sections(populated)
    if is_pentest_document(doc):
        changed_summary = populate_pentest_summaries(doc)
        changed_glossary = populate_glossary(doc)
        if changed_summary or changed_glossary:
            populated = render_markdown(doc)
    return populated


def _markdown_to_latex_body_with_illustrations(
    markdown_text: str,
    populate_risk_summary: bool = True,
) -> tuple[str, list[tuple[str, str, str]]]:
    """Convert Markdown into LaTeX body and collect chart/table/graph illustrations."""
    if populate_risk_summary:
        markdown_text = _prepare_report_markdown(markdown_text)
    lines = markdown_text.splitlines()
    out: list[str] = []
    list_stack: list[tuple[str, int]] = []
    para_buffer: list[str] = []
    illustrations: list[tuple[str, str, str]] = []

    def flush_paragraph() -> None:
        if para_buffer:
            joined = " ".join(line.strip() for line in para_buffer)
            out.append(convert_inline(joined, illustrations))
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
    current_h1: str | None = None
    findings_h2_count = 0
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
            if level == 1:
                current_h1 = title.strip().lower()
                findings_h2_count = 0
                out.append(r"\clearpage")
            elif level == 2 and current_h1 in ("findings", "detail findings", "detailed findings"):
                findings_h2_count += 1
                if findings_h2_count > 1:
                    out.append(r"\clearpage")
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

        # 4b. Standalone Markdown image
        img_match = STANDALONE_IMAGE_RE.match(line)
        if img_match:
            flush_paragraph()
            close_lists()
            alt_text = img_match.group(1) or ""
            clean_path = _clean_image_path(img_match.group(2))
            gfx_path = _format_includegraphics_path(clean_path)

            out.append(r"\begin{figure}[H]")
            out.append(r"    \centering")
            out.append(
                rf"    \includegraphics[width=0.9\textwidth,height=0.7\textheight,keepaspectratio]{{{gfx_path}}}"
            )
            if _is_illustration_image(alt_text, clean_path):
                label_id = f"ill:{len(illustrations) + 1}"
                display = _illustration_display_name(alt_text, clean_path)
                illustrations.append((label_id, display, clean_path))
                out.append(rf"    \caption{{{convert_inline(display)}}}")
                out.append(rf"    \label{{{label_id}}}")
            elif alt_text.strip():
                out.append(rf"    \caption*{{{convert_inline(alt_text.strip())}}}")
            out.append(r"\end{figure}")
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
            sep_line = lines[i + 1]
            i += 2
            body_rows: list[list[str]] = []
            while i < total and lines[i].strip() and "|" in lines[i]:
                row_cells = _split_table_row(lines[i])
                body_rows.append([row_cells[c] if c < len(row_cells) else "" for c in range(len(headers))])
                i += 1

            base_aligns = list(_table_alignments(sep_line, len(headers)))
            if len(headers) >= 2:
                long_cols = [
                    c
                    for c in range(len(headers))
                    if any(len(row[c]) > 45 for row in body_rows)
                ]
                if long_cols:
                    width_share = round(0.55 / len(long_cols), 2)
                    for c in long_cols:
                        base_aligns[c] = rf"p{{{width_share:.2f}\textwidth}}"

            out.append(r"\begin{center}")
            out.append(rf"\begin{{tabular}}{{{''.join(base_aligns)}}}")
            out.append(r"\toprule")
            out.append(" & ".join(rf"\textbf{{{convert_inline(h, illustrations)}}}" for h in headers) + r" \\")
            out.append(r"\midrule")
            for padded in body_rows:
                out.append(" & ".join(convert_inline(cell, illustrations) for cell in padded) + r" \\")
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
                quote_lines.append(convert_inline(qm.group(1), illustrations))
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

            out.append(rf"    \item {convert_inline(item_text, illustrations)}")
            i += 1
            continue

        # 8. List continuation line or normal paragraph text
        if list_stack and line.startswith((" ", "\t")):
            out[-1] = f"{out[-1]} {convert_inline(line.strip(), illustrations)}"
            i += 1
            continue

        if list_stack:
            close_lists()

        para_buffer.append(line)
        i += 1

    flush_paragraph()
    close_lists()
    return "\n".join(out).strip() + "\n", illustrations


def markdown_to_latex_body(markdown_text: str, populate_risk_summary: bool = True) -> str:
    """Convert a Markdown document string into a LaTeX body string."""
    body, _ = _markdown_to_latex_body_with_illustrations(
        markdown_text, populate_risk_summary=populate_risk_summary
    )
    return body


def build_list_of_illustrations_latex(illustrations: list[tuple[str, str, str]]) -> str:
    """Render a List of Illustrations LaTeX block for chart/table/graph images."""
    if not illustrations:
        return ""
    lines = [
        r"\section*{List of Illustrations}",
        r"\addcontentsline{toc}{section}{List of Illustrations}",
        r"\begin{itemize}[leftmargin=*]",
    ]
    for idx, (label_id, display, image_path) in enumerate(illustrations, start=1):
        escaped_name = escape_latex(Path(image_path).name)
        lines.append(
            rf"    \item \hyperref[{label_id}]{{Illustration {idx}: {escape_latex(display)} (\texttt{{{escaped_name}}})}} \dotfill\ Page~\pageref{{{label_id}}}"
        )
    lines.extend([r"\end{itemize}", r"\newpage"])
    return "\n".join(lines) + "\n"


def _extract_report_classification(doc) -> str | None:
    """Extract non-TODO report classification from Document Control sections if present."""
    for sec in doc.sections:
        title = sec.title.strip().lower()
        if title == "report classification":
            for line in sec.body.splitlines():
                if "classification level:" in line.lower():
                    val = line.split(":", 1)[1].strip().strip("`*_[] ")
                    if val and "todo" not in val.lower():
                        return val
        elif title == "document properties":
            for line in sec.body.splitlines():
                if "document classification" in line.lower() and "|" in line:
                    cells = _split_table_row(line)
                    if len(cells) >= 2:
                        val = cells[1].strip().strip("`*_[] ")
                        if val and "todo" not in val.lower():
                            return val
    return None


def _apply_template_metadata(
    template_text: str,
    metadata: dict[str, str],
    raw_keys: set[str] | None = None,
) -> str:
    """Substitute {{KEY}} placeholders in LaTeX templates with safely escaped values."""
    raw = raw_keys or set()
    result = template_text
    for key, value in metadata.items():
        placeholder = f"{{{{{key}}}}}"
        if key in raw or (key == "DATE" and value.startswith("\\")):
            replacement = value
        else:
            replacement = escape_latex(value)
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

    doc = parse_markdown_sections(markdown_text)
    pentest = is_pentest_document(doc)
    classification = _extract_report_classification(doc) or "Confidential"

    body, illustrations = _markdown_to_latex_body_with_illustrations(markdown_text)
    illustrations_latex = build_list_of_illustrations_latex(illustrations)

    defaults = {
        "TITLE": "Penetration Testing Report" if pentest else "Vulnerability Assessment Report",
        "SUBTITLE": (
            "Penetration Testing Report"
            if pentest
            else "Cybersecurity Vulnerability Assessment Report"
        ),
        "AUTHOR": "Security Assessment Team",
        "CLIENT": "Target Organization",
        "CLASSIFICATION": classification,
        "DATE": r"\today",
        "LIST_OF_ILLUSTRATIONS": illustrations_latex,
    }
    if metadata:
        for k, v in metadata.items():
            if v.strip():
                defaults[k] = v.strip()

    raw_header_template = header_path.read_text(encoding="utf-8")
    has_loi_placeholder = "{{LIST_OF_ILLUSTRATIONS}}" in raw_header_template
    header = _apply_template_metadata(
        raw_header_template,
        defaults,
        raw_keys={"LIST_OF_ILLUSTRATIONS"},
    )
    footer = _apply_template_metadata(footer_path.read_text(encoding="utf-8"), defaults)

    if illustrations_latex and not has_loi_placeholder:
        return f"{header.rstrip()}\n\n{illustrations_latex.strip()}\n\n{body.strip()}\n\n{footer.lstrip()}"
    return f"{header.rstrip()}\n\n{body.strip()}\n\n{footer.lstrip()}"
