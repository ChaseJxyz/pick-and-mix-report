# Pick and Mix Report

A terminal-based Python tool to assemble, organize, and compile cybersecurity vulnerability assessment reports from modular Markdown templates into LaTeX.

## Features

1. **Build new report** — Choose between a standard **Vulnerability Assessment Report** (`templates/core_sections.md`) or a **Penetration Testing Report** (`templates/pentest_sections.md`, including Document Control, Scope, Objectives, Assumptions, Timeline, Summary of Findings/Recommendations, References, and an auto-populated Glossary), select vulnerabilities from `vulnerabilities/*.md`, and export a Markdown skeleton report.
2. **Edit report** — Visualize any Markdown report as an `h1`–`h3` section tree and add custom sections, vulnerabilities, or pentest report sections, remove, or reorder sections, then save in place or to a new file.
3. **Compile to latex** — Scan the Markdown report's vulnerability `### Risk Level` sections (`- **Severity:** ...`) to populate `# Risk Assessment` (and `Summary of Findings`, `Summary of Recommendations`, and `Glossary` for pentest reports), include embedded Markdown images (adding images with `chart`, `table`, or `graph` in their name to a **List of Illustrations** after the Table of Contents), and convert the report into `.tex` using `templates/latex_header.tex` and `templates/latex_footer.tex`.

## Usage

Run with Python 3 (no third-party packages required):

```bash
python3 main.py
```

Generated reports are saved under `reports/` by default unless you specify a path.

## Adding New Vulnerabilities & Customizing Templates

- **Add a vulnerability:** Create a new `.md` file in `vulnerabilities/` (for example, `vulnerabilities/ssrf.md`) starting with a `## Vulnerability Name` heading and `###` subsections. The program automatically discovers all `.md` files in `vulnerabilities/` (excluding `list.md` and `README.md`) and adds them to the selection menu.
- **Customize report structure:** Edit `templates/core_sections.md` (vulnerability assessment) or `templates/pentest_sections.md` (penetration testing). Selected vulnerabilities are inserted under `# Findings` (or at an optional `<!-- VULNERABILITIES -->` marker).
- **Customize LaTeX layout:** Edit `templates/latex_header.tex` and `templates/latex_footer.tex`. Supported metadata placeholders are `{{TITLE}}`, `{{SUBTITLE}}`, `{{CLIENT}}`, `{{AUTHOR}}`, `{{CLASSIFICATION}}`, `{{DATE}}`, and `{{LIST_OF_ILLUSTRATIONS}}`.
