"""Utilities for parsing, visualizing, and reordering Markdown h1-h3 sections."""

from __future__ import annotations

from dataclasses import dataclass, field
import re

HEADING_RE = re.compile(r"^(#{1,3})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


@dataclass
class Section:
    """Represents a Markdown section headed by h1, h2, or h3."""

    level: int
    title: str
    body: str = ""

    def render(self) -> str:
        """Render this section back into Markdown text."""
        header = f"{'#' * self.level} {self.title}"
        body_clean = self.body.strip("\n")
        if body_clean:
            return f"{header}\n\n{body_clean}"
        return header


@dataclass
class MarkdownDocument:
    """Represents a Markdown document split into preamble and h1-h3 sections."""

    preamble: str = ""
    sections: list[Section] = field(default_factory=list)


def parse_markdown_sections(text: str) -> MarkdownDocument:
    """Parse Markdown text into a preamble and a list of h1-h3 Section objects.

    Headers inside fenced code blocks (``` or ~~~) are ignored.
    """
    lines = text.splitlines()
    preamble_lines: list[str] = []
    sections: list[Section] = []

    current_level: int | None = None
    current_title: str = ""
    current_body_lines: list[str] = []
    in_fence = False
    fence_marker = ""

    for line in lines:
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif line.lstrip().startswith(fence_marker):
                in_fence = False
                fence_marker = ""

        heading_match = None if in_fence else HEADING_RE.match(line)
        if heading_match:
            if current_level is not None:
                sections.append(
                    Section(
                        level=current_level,
                        title=current_title,
                        body="\n".join(current_body_lines).strip("\n"),
                    )
                )
            current_level = len(heading_match.group(1))
            current_title = heading_match.group(2).strip()
            current_body_lines = []
        else:
            if current_level is None:
                preamble_lines.append(line)
            else:
                current_body_lines.append(line)

    if current_level is not None:
        sections.append(
            Section(
                level=current_level,
                title=current_title,
                body="\n".join(current_body_lines).strip("\n"),
            )
        )

    return MarkdownDocument(
        preamble="\n".join(preamble_lines).strip("\n"),
        sections=sections,
    )


def render_markdown(doc: MarkdownDocument) -> str:
    """Render a MarkdownDocument back to clean Markdown text."""
    parts: list[str] = []
    preamble_clean = doc.preamble.strip("\n")
    if preamble_clean:
        parts.append(preamble_clean)

    for section in doc.sections:
        parts.append(section.render())

    if not parts:
        return ""
    return "\n\n".join(parts) + "\n"


def subtree_end_index(sections: list[Section], start_idx: int) -> int:
    """Return the exclusive end index of the section at start_idx and its descendants."""
    if not 0 <= start_idx < len(sections):
        raise IndexError(f"Section index {start_idx} out of range")
    base_level = sections[start_idx].level
    idx = start_idx + 1
    while idx < len(sections) and sections[idx].level > base_level:
        idx += 1
    return idx


def find_parent_index(sections: list[Section], idx: int) -> int | None:
    """Find the index of the nearest preceding section with a lower level, or None."""
    target_level = sections[idx].level
    for i in range(idx - 1, -1, -1):
        if sections[i].level < target_level:
            return i
    return None


def find_sibling_indices(sections: list[Section], idx: int) -> list[int]:
    """Return indices of siblings sharing the same parent scope and level."""
    parent_idx = find_parent_index(sections, idx)
    target_level = sections[idx].level

    if parent_idx is None:
        scope_start = 0
        scope_end = len(sections)
    else:
        scope_start = parent_idx + 1
        scope_end = subtree_end_index(sections, parent_idx)

    siblings: list[int] = []
    i = scope_start
    while i < scope_end:
        if sections[i].level == target_level:
            siblings.append(i)
            i = subtree_end_index(sections, i)
        else:
            i += 1
    return siblings


def remove_section_subtree(doc: MarkdownDocument, idx: int) -> list[Section]:
    """Remove the section at idx and all its child subsections; return removed list."""
    end_idx = subtree_end_index(doc.sections, idx)
    removed = doc.sections[idx:end_idx]
    del doc.sections[idx:end_idx]
    return removed


def move_section_up(doc: MarkdownDocument, idx: int) -> int | None:
    """Move the section subtree at idx before its previous sibling. Returns new index or None."""
    siblings = find_sibling_indices(doc.sections, idx)
    pos = siblings.index(idx)
    if pos == 0:
        return None
    prev_idx = siblings[pos - 1]
    return move_section_subtree(doc, idx, prev_idx, position="before")


def move_section_down(doc: MarkdownDocument, idx: int) -> int | None:
    """Move the section subtree at idx after its next sibling. Returns new index or None."""
    siblings = find_sibling_indices(doc.sections, idx)
    pos = siblings.index(idx)
    if pos == len(siblings) - 1:
        return None
    next_idx = siblings[pos + 1]
    return move_section_subtree(doc, idx, next_idx, position="after")


def move_section_subtree(
    doc: MarkdownDocument,
    src_idx: int,
    target_idx: int,
    position: str = "before",
) -> int:
    """Move section subtree at src_idx before or after target_idx's subtree.

    Returns the new starting index of the moved section.
    """
    if position not in ("before", "after"):
        raise ValueError("position must be 'before' or 'after'")

    src_end = subtree_end_index(doc.sections, src_idx)
    if src_idx <= target_idx < src_end:
        raise ValueError("Cannot move a section relative to itself or its own descendant")

    block = doc.sections[src_idx:src_end]
    block_len = len(block)

    if position == "before":
        insert_idx = target_idx
    else:
        insert_idx = subtree_end_index(doc.sections, target_idx)

    del doc.sections[src_idx:src_end]
    if insert_idx > src_idx:
        insert_idx -= block_len

    doc.sections[insert_idx:insert_idx] = block
    return insert_idx


def insert_sections(doc: MarkdownDocument, new_sections: list[Section], index: int) -> None:
    """Insert a list of sections into doc at the specified flat index."""
    clamped = max(0, min(index, len(doc.sections)))
    doc.sections[clamped:clamped] = new_sections


def format_section_tree(doc: MarkdownDocument) -> str:
    """Format a numbered ASCII tree of all h1-h3 headers in the document."""
    if not doc.sections:
        return "(No h1-h3 sections found)"

    lines: list[str] = []
    if doc.preamble.strip():
        lines.append("    [Preamble text present before first heading]")

    sections = doc.sections
    total = len(sections)
    width = len(str(total))

    # Precompute whether each section has a following sibling under its parent scope
    has_next_sibling: list[bool] = [False] * total
    for idx in range(total):
        siblings = find_sibling_indices(sections, idx)
        has_next_sibling[idx] = idx != siblings[-1]

    # Track ancestor stack of indices to draw vertical guide bars accurately
    ancestor_stack: list[int] = []
    for idx, section in enumerate(sections):
        while ancestor_stack and sections[ancestor_stack[-1]].level >= section.level:
            ancestor_stack.pop()

        num_str = f"{idx + 1:>{width}}."
        if not ancestor_stack:
            prefix = ""
            branch = ""
        else:
            guides: list[str] = []
            for anc_idx in ancestor_stack[1:]:
                guides.append("│   " if has_next_sibling[anc_idx] else "    ")
            prefix = "".join(guides)
            branch = "├── " if has_next_sibling[idx] else "└── "

        hashes = "#" * section.level
        lines.append(f"{num_str} {prefix}{branch}{hashes} {section.title}")
        ancestor_stack.append(idx)

    return "\n".join(lines)
