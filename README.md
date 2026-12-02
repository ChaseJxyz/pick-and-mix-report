# Pick and Mix Report

A terminal-based Python tool to assemble, organize, and compile cybersecurity vulnerability assessment reports from modular Markdown templates into LaTeX.

## Features

1. **Build new report** — Select vulnerabilities from `vulnerabilities/*.md`, combine them with `templates/core_sections.md`, and export a single Markdown skeleton report ready for manual editing.
2. **Edit report** — Visualize any Markdown report as an `h1`–`h3` section tree and add, remove, or reorder sections (including nested subsections), then save in place or to a new file.
3. **Compile to latex** — Scan the Markdown report's vulnerability `### Risk Level` sections (`- **Severity:** ...`) to automatically list each finding under the matching `## ... Severity Vulnerability` heading under `# Risk Assessment`, and convert the report into a `.tex` file wrapped with `templates/latex_header.tex` and `templates/latex_footer.tex`.

## Usage

Run with Python 3 (no third-party packages required):

```bash
python3 main.py
```

Generated reports are saved under `reports/` by default unless you specify a path.

## Adding New Vulnerabilities & Customizing Templates

- **Add a vulnerability:** Create a new `.md` file in `vulnerabilities/` (for example, `vulnerabilities/ssrf.md`) starting with a `## Vulnerability Name` heading and `###` subsections. The program automatically discovers all `.md` files in `vulnerabilities/` (excluding `list.md` and `README.md`) and adds them to the selection menu.
- **Customize core report structure:** Edit `templates/core_sections.md`. Selected vulnerabilities are inserted under `# Findings` (or at an optional `<!-- VULNERABILITIES -->` marker).
- **Customize LaTeX layout:** Edit `templates/latex_header.tex` and `templates/latex_footer.tex`. Supported metadata placeholders are `{{TITLE}}`, `{{CLIENT}}`, `{{AUTHOR}}`, and `{{DATE}}`.
