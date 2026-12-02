"""Interactive terminal interface for the vulnerability assessment report tool."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .builder import build_report, load_vulnerabilities, parse_vulnerability_sections
from .latex import compile_markdown_to_latex
from .markdown_sections import (
    MarkdownDocument,
    Section,
    format_section_tree,
    insert_sections,
    move_section_down,
    move_section_subtree,
    move_section_up,
    parse_markdown_sections,
    remove_section_subtree,
    render_markdown,
    subtree_end_index,
)
from .pentest import (
    duplicate_recommendations_section,
    is_pentest_document,
    populate_glossary,
    populate_pentest_summaries,
)


class ReportCLI:
    """Terminal menu application for building, editing, and compiling reports."""

    def __init__(self, base_dir: Path | None = None) -> None:
        self.base_dir = (base_dir or Path.cwd()).resolve()
        self.templates_dir = self.base_dir / "templates"
        self.vulnerabilities_dir = self.base_dir / "vulnerabilities"
        self.reports_dir = self.base_dir / "reports"
        self.core_template_path = self.templates_dir / "core_sections.md"
        self.pentest_template_path = self.templates_dir / "pentest_sections.md"
        self.latex_header_path = self.templates_dir / "latex_header.tex"
        self.latex_footer_path = self.templates_dir / "latex_footer.tex"

    def run(self) -> None:
        """Start the main interactive terminal menu loop."""
        while True:
            self._print_header("Cybersecurity Vulnerability Report Generator")
            print("1. Build new report")
            print("2. Edit report")
            print("3. Compile to latex")
            print("4. Exit")
            print()

            choice = self._prompt("Select an option (1-4): ").strip().lower()
            if choice in ("1", "build"):
                self.build_new_report_flow()
            elif choice in ("2", "edit"):
                self.edit_report_flow()
            elif choice in ("3", "compile", "latex"):
                self.compile_to_latex_flow()
            elif choice in ("4", "q", "quit", "exit"):
                print("\nGoodbye.")
                return
            else:
                print("\nInvalid selection. Please choose 1, 2, 3, or 4.")
                self._pause()

    # ------------------------------------------------------------------
    # Option 1: Build new report
    # ------------------------------------------------------------------

    def build_new_report_flow(self) -> None:
        """Interactive flow to choose report type, pick vulnerabilities, and save Markdown."""
        self._print_header("Build New Report — Select Report Type")
        print("  1. Vulnerability Assessment Report (core sections)")
        print("  2. Penetration Testing Report (includes pentest sections, summaries & glossary)")
        print("  3. Cancel")
        type_choice = self._prompt("\nSelect report type (1-3): ").strip()

        if type_choice == "1":
            template_path = self.core_template_path
            report_type = "standard"
        elif type_choice == "2":
            template_path = self.pentest_template_path
            report_type = "pentest"
        else:
            return

        if not template_path.is_file():
            print(f"\nError: Missing template at {template_path}")
            self._pause()
            return

        vulns = load_vulnerabilities(self.vulnerabilities_dir)
        if not vulns:
            print(f"\nNo vulnerability Markdown files found in {self.vulnerabilities_dir}")
            self._pause()
            return

        selected: set[int] = set()

        while True:
            self._print_header("Build New Report — Select Vulnerabilities")
            for idx, vuln in enumerate(vulns, start=1):
                mark = "x" if idx - 1 in selected else " "
                print(f" {idx:>2}. [{mark}] {vuln.name}")

            print()
            print(f"Selected: {len(selected)} of {len(vulns)}")
            print("Commands: enter numbers/ranges to toggle (e.g. 1,3,5-7),")
            print("          [a] Select all  [n] Clear all  [d] Done  [q] Cancel")

            raw = self._prompt("\n> ").strip().lower()
            if not raw:
                continue
            if raw in ("q", "cancel"):
                return
            if raw in ("a", "all"):
                selected = set(range(len(vulns)))
                continue
            if raw in ("n", "none", "clear"):
                selected.clear()
                continue
            if raw in ("d", "done"):
                break

            indices = self._parse_number_selection(raw, len(vulns))
            if indices is None:
                print("Invalid input. Use numbers/ranges like '1, 4, 6-8' or a command.")
                self._pause()
                continue
            for idx in indices:
                if idx in selected:
                    selected.remove(idx)
                else:
                    selected.add(idx)

        chosen_vulns = [vulns[i] for i in sorted(selected)]
        if not chosen_vulns:
            confirm = self._prompt(
                "\nNo vulnerabilities selected. Build report with core sections only? (y/n): "
            ).strip().lower()
            if confirm not in ("y", "yes"):
                return

        default_name = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        name_input = self._prompt(
            f"\nEnter name for the report file (default: {default_name}): "
        ).strip()
        if not name_input:
            name_input = default_name

        output_path = self._resolve_output_path(name_input, default_dir=self.reports_dir, suffix=".md")
        if output_path.exists():
            overwrite = self._prompt(
                f"File '{output_path}' already exists. Overwrite? (y/n): "
            ).strip().lower()
            if overwrite not in ("y", "yes"):
                print("Save cancelled.")
                self._pause()
                return

        output_path.parent.mkdir(parents=True, exist_ok=True)
        report_md = build_report(template_path, chosen_vulns, report_type=report_type)
        output_path.write_text(report_md, encoding="utf-8")

        print(f"\nReport created: {output_path}")
        print(f"Included {len(chosen_vulns)} vulnerability section(s).")
        self._pause()

    # ------------------------------------------------------------------
    # Option 2: Edit report
    # ------------------------------------------------------------------

    def edit_report_flow(self) -> None:
        """Interactive flow to add, remove, and reorder h1-h3 sections in a report."""
        report_path = self._choose_markdown_file("Edit Report — Select Report File")
        if report_path is None:
            return

        doc = parse_markdown_sections(report_path.read_text(encoding="utf-8"))
        dirty = False

        while True:
            status = " [unsaved changes]" if dirty else ""
            self._print_header(f"Edit Report: {report_path.name}{status}")
            print(format_section_tree(doc))
            print()
            print("Actions:")
            print("  [a] Add section        [r] Remove section    [m] Move / re-order section")
            print("  [s] Save & finish      [q] Return to menu")

            action = self._prompt("\n> ").strip().lower()
            if action in ("a", "add"):
                if self._editor_add_section(doc):
                    dirty = True
            elif action in ("r", "remove", "del", "delete"):
                if self._editor_remove_section(doc):
                    dirty = True
            elif action in ("m", "move", "reorder"):
                if self._editor_move_section(doc):
                    dirty = True
            elif action in ("s", "save"):
                saved = self._editor_save(doc, report_path)
                if saved:
                    return
            elif action in ("q", "quit", "cancel"):
                if dirty:
                    confirm = self._prompt(
                        "You have unsaved changes. Discard and return to menu? (y/n): "
                    ).strip().lower()
                    if confirm not in ("y", "yes"):
                        continue
                return
            else:
                print("Invalid action. Choose a, r, m, s, or q.")
                self._pause()

    def _editor_add_section(self, doc: MarkdownDocument) -> bool:
        """Add a custom section, a vulnerability template, or pentest report content."""
        print("\nAdd Section:")
        print("  1. Custom blank section")
        print("  2. Vulnerability from library")
        print("  3. Pentesting report content (from pentest template)")
        print("  4. Cancel")
        kind = self._prompt("Choose (1-4): ").strip()

        if kind == "1":
            level_raw = self._prompt("Heading level (1=H1, 2=H2, 3=H3, default 2): ").strip()
            if not level_raw:
                level = 2
            elif level_raw in ("1", "2", "3"):
                level = int(level_raw)
            else:
                print("Invalid heading level.")
                self._pause()
                return False

            title = self._prompt("Section title: ").strip()
            if not title:
                print("Title cannot be empty.")
                self._pause()
                return False

            body = self._prompt(
                "Initial placeholder text (optional, press Enter for default TODO): "
            ).strip()
            if not body:
                body = "[TODO: Fill in section details]"

            new_sections = [Section(level=level, title=title, body=body)]
            default_pos = len(doc.sections)
        elif kind == "2":
            vulns = load_vulnerabilities(self.vulnerabilities_dir)
            if not vulns:
                print("No vulnerability templates available.")
                self._pause()
                return False
            print("\nAvailable vulnerabilities:")
            for idx, v in enumerate(vulns, start=1):
                print(f"  {idx:>2}. {v.name}")
            pick = self._prompt("Select vulnerability number (or Enter to cancel): ").strip()
            if not pick:
                return False
            if not pick.isdigit() or not (1 <= int(pick) <= len(vulns)):
                print("Invalid selection.")
                self._pause()
                return False

            pentest_mode = is_pentest_document(doc)
            new_sections = parse_vulnerability_sections(
                vulns[int(pick) - 1], pentest_format=pentest_mode
            )
            findings_idx = next(
                (
                    idx
                    for idx, sec in enumerate(doc.sections)
                    if sec.level == 1 and sec.title.strip().lower() == "findings"
                ),
                None,
            )
            default_pos = (
                subtree_end_index(doc.sections, findings_idx)
                if findings_idx is not None
                else len(doc.sections)
            )
        elif kind == "3":
            return self._editor_add_pentest_content(doc)
        else:
            return False

        insert_idx = self._prompt_insert_index(doc, default_index=default_pos)
        if insert_idx is None:
            return False

        insert_sections(doc, new_sections, insert_idx)
        if kind == "2":
            duplicate_recommendations_section(doc)
        if is_pentest_document(doc):
            populate_pentest_summaries(doc)
            populate_glossary(doc)
        return True

    def _editor_add_pentest_content(self, doc: MarkdownDocument) -> bool:
        """Merge missing pentest report sections (Document Control, Objectives, Glossary, etc.)."""
        if not self.pentest_template_path.is_file():
            print(f"Pentest template not found: {self.pentest_template_path}")
            self._pause()
            return False

        pentest_doc = parse_markdown_sections(
            self.pentest_template_path.read_text(encoding="utf-8")
        )
        existing_h1 = {sec.title.strip().lower() for sec in doc.sections if sec.level == 1}
        added_any = False

        # Insert top-level pentest sections that do not yet exist in doc
        i = 0
        front_matter: list[Section] = []
        end_matter: list[Section] = []
        while i < len(pentest_doc.sections):
            sec = pentest_doc.sections[i]
            end_i = subtree_end_index(pentest_doc.sections, i)
            block = pentest_doc.sections[i:end_i]
            title_lower = sec.title.strip().lower()
            if title_lower not in existing_h1:
                if title_lower in ("document control", "executive summary"):
                    front_matter.extend(block)
                elif title_lower in ("references", "glossary"):
                    end_matter.extend(block)
            i = end_i

        if front_matter:
            insert_sections(doc, front_matter, 0)
            added_any = True

        if end_matter:
            appendix_idx = next(
                (
                    idx
                    for idx, sec in enumerate(doc.sections)
                    if sec.level == 1 and sec.title.strip().lower() == "appendix"
                ),
                None,
            )
            pos = appendix_idx if appendix_idx is not None else len(doc.sections)
            insert_sections(doc, end_matter, pos)
            added_any = True

        if populate_pentest_summaries(doc):
            added_any = True
        if populate_glossary(doc):
            added_any = True

        if not added_any:
            print("All pentest report sections are already present.")
            self._pause()
            return False
        print("Added pentesting report sections.")
        return True

    def _prompt_insert_index(self, doc: MarkdownDocument, default_index: int) -> int | None:
        """Prompt user where to insert new sections (at end, default, before/after #)."""
        if not doc.sections:
            return 0

        print("\nWhere would you like to insert?")
        print(f"  [Enter] Default position (slot {default_index + 1})")
        print("  [b <num>] Before section <num>")
        print("  [a <num>] After section <num> (and its subsections)")
        print("  [end] At end of document")
        raw = self._prompt("> ").strip().lower()

        if not raw:
            return default_index
        if raw == "end":
            return len(doc.sections)

        parts = raw.split()
        if len(parts) == 2 and parts[0] in ("b", "before", "a", "after") and parts[1].isdigit():
            sec_num = int(parts[1])
            if not (1 <= sec_num <= len(doc.sections)):
                print("Section number out of range.")
                self._pause()
                return None
            idx = sec_num - 1
            if parts[0] in ("b", "before"):
                return idx
            return subtree_end_index(doc.sections, idx)

        print("Invalid position format.")
        self._pause()
        return None

    def _editor_remove_section(self, doc: MarkdownDocument) -> bool:
        """Prompt for a section number and remove it (along with child subsections)."""
        if not doc.sections:
            print("No sections to remove.")
            self._pause()
            return False

        raw = self._prompt("Enter section number to remove (or Enter to cancel): ").strip()
        if not raw:
            return False
        if not raw.isdigit() or not (1 <= int(raw) <= len(doc.sections)):
            print("Invalid section number.")
            self._pause()
            return False

        idx = int(raw) - 1
        end_idx = subtree_end_index(doc.sections, idx)
        child_count = end_idx - idx - 1
        target = doc.sections[idx]
        extra = f" and its {child_count} subsection(s)" if child_count > 0 else ""
        confirm = self._prompt(
            f"Remove '{'#' * target.level} {target.title}'{extra}? (y/n): "
        ).strip().lower()
        if confirm not in ("y", "yes"):
            return False

        remove_section_subtree(doc, idx)
        return True

    def _editor_move_section(self, doc: MarkdownDocument) -> bool:
        """Prompt to reorder a section subtree within the document."""
        if len(doc.sections) < 2:
            print("Need at least 2 sections to reorder.")
            self._pause()
            return False

        raw = self._prompt("Enter section number to move (or Enter to cancel): ").strip()
        if not raw:
            return False
        if not raw.isdigit() or not (1 <= int(raw) <= len(doc.sections)):
            print("Invalid section number.")
            self._pause()
            return False

        src_idx = int(raw) - 1
        src = doc.sections[src_idx]
        print(f"\nMoving '{'#' * src.level} {src.title}' (with any subsections):")
        print("  [u] Move up (swap with previous sibling)")
        print("  [d] Move down (swap with next sibling)")
        print("  [b <num>] Move before section <num>")
        print("  [a <num>] Move after section <num>")

        cmd = self._prompt("> ").strip().lower()
        if not cmd:
            return False

        if cmd in ("u", "up"):
            moved = move_section_up(doc, src_idx)
            if moved is None:
                print("Section is already the first sibling in its group.")
                self._pause()
                return False
            return True

        if cmd in ("d", "down"):
            moved = move_section_down(doc, src_idx)
            if moved is None:
                print("Section is already the last sibling in its group.")
                self._pause()
                return False
            return True

        parts = cmd.split()
        if len(parts) == 2 and parts[0] in ("b", "before", "a", "after") and parts[1].isdigit():
            target_num = int(parts[1])
            if not (1 <= target_num <= len(doc.sections)):
                print("Target section number out of range.")
                self._pause()
                return False
            pos = "before" if parts[0] in ("b", "before") else "after"
            try:
                move_section_subtree(doc, src_idx, target_num - 1, position=pos)
                return True
            except ValueError as exc:
                print(f"Cannot move section: {exc}")
                self._pause()
                return False

        print("Invalid move command.")
        self._pause()
        return False

    def _editor_save(self, doc: MarkdownDocument, original_path: Path) -> bool:
        """Save edited Markdown either over original_path or to a new file."""
        print("\nSave Options:")
        print(f"  1. Save over '{original_path}'")
        print("  2. Save as new file")
        print("  3. Cancel")
        choice = self._prompt("Choose (1-3): ").strip()

        if choice == "1":
            target_path = original_path
        elif choice == "2":
            new_name = self._prompt("Enter new filename or path: ").strip()
            if not new_name:
                print("Filename cannot be empty.")
                self._pause()
                return False
            target_path = self._resolve_output_path(
                new_name, default_dir=original_path.parent, suffix=".md"
            )
            if target_path.exists():
                overwrite = self._prompt(
                    f"File '{target_path}' already exists. Overwrite? (y/n): "
                ).strip().lower()
                if overwrite not in ("y", "yes"):
                    return False
        else:
            return False

        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(render_markdown(doc), encoding="utf-8")
        print(f"\nSaved report to: {target_path}")
        self._pause()
        return True

    # ------------------------------------------------------------------
    # Option 3: Compile to LaTeX
    # ------------------------------------------------------------------

    def compile_to_latex_flow(self) -> None:
        """Interactive flow to convert a Markdown report into a LaTeX file."""
        if not self.latex_header_path.is_file() or not self.latex_footer_path.is_file():
            print(
                f"\nError: Missing LaTeX templates in {self.templates_dir} "
                "(expected latex_header.tex and latex_footer.tex)."
            )
            self._pause()
            return

        report_path = self._choose_markdown_file("Compile to LaTeX — Select Markdown File")
        if report_path is None:
            return

        default_title = report_path.stem.replace("_", " ").replace("-", " ").title()
        print("\nReport Metadata (press Enter to accept default):")
        title = self._prompt(f"  Report Title [{default_title}]: ").strip() or default_title
        client = self._prompt("  Client / Target [Target Organization]: ").strip() or "Target Organization"
        author = self._prompt("  Author [Security Assessment Team]: ").strip() or "Security Assessment Team"
        date = self._prompt(r"  Date [\today]: ").strip() or r"\today"

        default_tex = report_path.with_suffix(".tex")
        tex_input = self._prompt(f"\nOutput LaTeX path [{default_tex}]: ").strip()
        output_path = (
            self._resolve_output_path(tex_input, default_dir=report_path.parent, suffix=".tex")
            if tex_input
            else default_tex
        )

        if output_path.exists():
            overwrite = self._prompt(
                f"File '{output_path}' already exists. Overwrite? (y/n): "
            ).strip().lower()
            if overwrite not in ("y", "yes"):
                print("Compilation cancelled.")
                self._pause()
                return

        markdown_text = report_path.read_text(encoding="utf-8")
        latex_output = compile_markdown_to_latex(
            markdown_text=markdown_text,
            header_path=self.latex_header_path,
            footer_path=self.latex_footer_path,
            metadata={
                "TITLE": title,
                "CLIENT": client,
                "AUTHOR": author,
                "DATE": date,
            },
        )

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(latex_output, encoding="utf-8")
        print(f"\nLaTeX file generated: {output_path}")
        self._pause()

    # ------------------------------------------------------------------
    # Shared helpers
    # ------------------------------------------------------------------

    def _discover_report_files(self) -> list[Path]:
        """Find candidate Markdown report files in reports/ and workspace root."""
        found: list[Path] = []
        if self.reports_dir.is_dir():
            found.extend(sorted(self.reports_dir.glob("*.md")))
        for path in sorted(self.base_dir.glob("*.md")):
            if path.name.lower() != "readme.md":
                found.append(path)
        return found

    def _choose_markdown_file(self, heading: str) -> Path | None:
        """Let the user choose a discovered report or enter a custom file path."""
        self._print_header(heading)
        candidates = self._discover_report_files()

        if candidates:
            print("Available Markdown reports:")
            for idx, path in enumerate(candidates, start=1):
                try:
                    rel = path.relative_to(self.base_dir)
                except ValueError:
                    rel = path
                print(f"  {idx:>2}. {rel}")
            print()
        else:
            print("No saved reports found in reports/ yet.\n")

        raw = self._prompt(
            "Enter a number from above, a file path, or press Enter to cancel: "
        ).strip()
        if not raw:
            return None

        if raw.isdigit() and candidates:
            idx = int(raw)
            if 1 <= idx <= len(candidates):
                return candidates[idx - 1]
            print("Selection out of range.")
            self._pause()
            return None

        candidate = Path(raw).expanduser()
        if not candidate.is_absolute():
            candidate = self.base_dir / candidate
        if not candidate.is_file() and (self.reports_dir / raw).is_file():
            candidate = self.reports_dir / raw

        if not candidate.is_file():
            print(f"File not found: {candidate}")
            self._pause()
            return None
        return candidate

    def _resolve_output_path(self, raw_name: str, default_dir: Path, suffix: str) -> Path:
        """Resolve a user-supplied filename or path with automatic extension."""
        path = Path(raw_name).expanduser()
        if path.suffix.lower() != suffix.lower():
            if suffix == ".tex" and path.suffix.lower() == ".md":
                path = path.with_suffix(suffix)
            else:
                path = Path(f"{path}{suffix}")

        if path.is_absolute():
            return path
        if len(path.parts) > 1:
            return self.base_dir / path
        return default_dir / path

    @staticmethod
    def _parse_number_selection(raw: str, max_num: int) -> list[int] | None:
        """Parse comma/space-separated numbers and ranges (e.g. '1, 3-5') into 0-based indices."""
        tokens = raw.replace(",", " ").split()
        if not tokens:
            return None

        result: list[int] = []
        for token in tokens:
            if "-" in token:
                parts = token.split("-", 1)
                if not (parts[0].isdigit() and parts[1].isdigit()):
                    return None
                start, end = int(parts[0]), int(parts[1])
                if start > end or start < 1 or end > max_num:
                    return None
                result.extend(range(start - 1, end))
            elif token.isdigit():
                val = int(token)
                if not (1 <= val <= max_num):
                    return None
                result.append(val - 1)
            else:
                return None

        return result

    @staticmethod
    def _print_header(title: str) -> None:
        border = "=" * max(48, len(title) + 4)
        print(f"\n{border}")
        print(f"  {title}")
        print(f"{border}")

    @staticmethod
    def _prompt(message: str) -> str:
        return input(message)

    @staticmethod
    def _pause() -> None:
        input("\nPress Enter to continue...")
