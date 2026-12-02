"""Report builder combining core template sections and selected vulnerabilities."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

from .markdown_sections import (
    Section,
    insert_sections,
    parse_markdown_sections,
    render_markdown,
    subtree_end_index,
)
from .pentest import (
    adapt_vulnerability_sections_for_pentest,
    duplicate_recommendations_section,
    is_pentest_document,
    populate_glossary,
    populate_pentest_summaries,
)

IGNORED_VULN_FILES = {"list.md", "readme.md"}
FIRST_HEADING_RE = re.compile(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
VULN_MARKER = "<!-- VULNERABILITIES -->"


@dataclass(frozen=True)
class VulnerabilityTemplate:
    """Represents a single vulnerability Markdown template loaded from disk."""

    name: str
    path: Path
    content: str


def _derive_vuln_name(path: Path, content: str) -> str:
    """Extract display name from the first Markdown heading or filename stem."""
    match = FIRST_HEADING_RE.search(content)
    if match:
        return match.group(1).strip()
    return path.stem.replace("_", " ").replace("-", " ").title()


def load_vulnerabilities(vulnerabilities_dir: Path) -> list[VulnerabilityTemplate]:
    """Load all vulnerability Markdown templates from vulnerabilities_dir.

    Automatically discovers every .md file except list.md, README.md, and
    files starting with an underscore, making manual additions effortless.
    """
    if not vulnerabilities_dir.is_dir():
        return []

    items: list[VulnerabilityTemplate] = []
    for path in sorted(vulnerabilities_dir.glob("*.md")):
        if path.name.lower() in IGNORED_VULN_FILES or path.name.startswith("_"):
            continue
        content = path.read_text(encoding="utf-8")
        items.append(
            VulnerabilityTemplate(
                name=_derive_vuln_name(path, content),
                path=path,
                content=content,
            )
        )

    items.sort(key=lambda item: item.name.lower())
    return items


def parse_vulnerability_sections(
    vuln: VulnerabilityTemplate,
    pentest_format: bool = False,
) -> list[Section]:
    """Parse a vulnerability template into Section objects suitable under # Findings."""
    doc = parse_markdown_sections(vuln.content)
    sections = list(doc.sections)

    if not sections:
        sections = [Section(level=2, title=vuln.name, body=vuln.content.strip("\n"))]
    else:
        if doc.preamble.strip():
            preamble_text = doc.preamble.strip("\n")
            sections[0] = Section(
                level=sections[0].level,
                title=sections[0].title,
                body=(f"{preamble_text}\n\n{sections[0].body}".strip("\n")),
            )

        min_level = min(sec.level for sec in sections)
        if min_level == 1:
            sections = [
                Section(level=min(3, sec.level + 1), title=sec.title, body=sec.body)
                for sec in sections
            ]

    if pentest_format:
        sections = adapt_vulnerability_sections_for_pentest(sections)
    return sections


def build_report(
    core_template_path: Path,
    selected_vulnerabilities: list[VulnerabilityTemplate],
    report_type: str = "standard",
) -> str:
    """Combine template sections with selected vulnerability templates into one Markdown string."""
    if not core_template_path.is_file():
        raise FileNotFoundError(f"Core template not found: {core_template_path}")

    core_text = core_template_path.read_text(encoding="utf-8")
    vuln_blocks = [vuln.content.strip("\n") for vuln in selected_vulnerabilities]

    if VULN_MARKER in core_text:
        combined_vulns = "\n\n".join(vuln_blocks)
        result = core_text.replace(VULN_MARKER, combined_vulns, 1)
        return result.rstrip() + "\n"

    doc = parse_markdown_sections(core_text)
    use_pentest = report_type == "pentest" or is_pentest_document(doc)

    vuln_sections: list[Section] = []
    for vuln in selected_vulnerabilities:
        vuln_sections.extend(parse_vulnerability_sections(vuln, pentest_format=use_pentest))

    if vuln_sections:
        findings_idx = next(
            (
                idx
                for idx, sec in enumerate(doc.sections)
                if sec.level == 1 and sec.title.strip().lower() == "findings"
            ),
            None,
        )

        if findings_idx is not None:
            insert_at = subtree_end_index(doc.sections, findings_idx)
            insert_sections(doc, vuln_sections, insert_at)
        else:
            appendix_idx = next(
                (
                    idx
                    for idx, sec in enumerate(doc.sections)
                    if sec.level == 1 and sec.title.strip().lower() == "appendix"
                ),
                None,
            )
            insert_at = appendix_idx if appendix_idx is not None else len(doc.sections)
            insert_sections(doc, [Section(level=1, title="Findings")] + vuln_sections, insert_at)

    duplicate_recommendations_section(doc)

    if use_pentest:
        populate_pentest_summaries(doc)
        populate_glossary(doc)

    return render_markdown(doc)
