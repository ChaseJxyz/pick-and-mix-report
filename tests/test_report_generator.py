"""Tests for the cybersecurity vulnerability assessment report generator."""

from __future__ import annotations

from io import StringIO
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from report_generator.builder import build_report, load_vulnerabilities
from report_generator.cli import ReportCLI
from report_generator.latex import (
    compile_markdown_to_latex,
    convert_inline,
    extract_vulnerabilities_by_severity,
    markdown_to_latex_body,
    populate_risk_assessment,
)
from report_generator.markdown_sections import (
    Section,
    format_section_tree,
    insert_sections,
    move_section_down,
    move_section_subtree,
    move_section_up,
    parse_markdown_sections,
    remove_section_subtree,
    render_markdown,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class BuilderTests(unittest.TestCase):
    def test_load_existing_vulnerabilities_ignores_list_md(self) -> None:
        vulns = load_vulnerabilities(REPO_ROOT / "vulnerabilities")
        self.assertEqual(len(vulns), 21)
        names = {v.name for v in vulns}
        self.assertIn("Broken Access Control", names)
        self.assertIn("Authentication Failures", names)
        self.assertIn("Cryptographic Failures", names)
        self.assertIn("Software Supply Chain Failure", names)
        self.assertIn("Insecure Design", names)
        self.assertIn("Software or Data Integrity Failures", names)
        self.assertIn("Security Logging and Alerting Failures", names)
        self.assertIn("Mishandling of Exceptional Conditions", names)
        self.assertNotIn("Broken Authentication", names)
        self.assertNotIn("Cryptographic Issues", names)
        self.assertNotIn("list", {v.path.stem.lower() for v in vulns})

    def test_manual_vulnerability_file_is_automatically_discovered(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vuln_dir = Path(tmp)
            (vuln_dir / "list.md").write_text("Ignore me\n", encoding="utf-8")
            (vuln_dir / "ssrf.md").write_text(
                "## Server-Side Request Forgery (SSRF)\n\n### Description\nTest\n",
                encoding="utf-8",
            )
            vulns = load_vulnerabilities(vuln_dir)
            self.assertEqual([v.name for v in vulns], ["Server-Side Request Forgery (SSRF)"])

    def test_build_report_inserts_vulnerabilities_under_findings(self) -> None:
        vulns = load_vulnerabilities(REPO_ROOT / "vulnerabilities")
        chosen = [v for v in vulns if v.name in ("Broken Access Control", "Injection")]
        report = build_report(REPO_ROOT / "templates" / "core_sections.md", chosen)

        doc = parse_markdown_sections(report)
        titles = [(s.level, s.title) for s in doc.sections]
        findings_pos = titles.index((1, "Findings"))
        risk_pos = titles.index((1, "Risk Assessment"))
        bac_pos = titles.index((2, "Broken Access Control"))
        inj_pos = titles.index((2, "Injection"))

        self.assertLess(findings_pos, bac_pos)
        self.assertLess(bac_pos, inj_pos)
        self.assertLess(inj_pos, risk_pos)


class SectionEditorTests(unittest.TestCase):
    SAMPLE_MD = (
        "# Executive Summary\n\nIntro text.\n\n"
        "# Findings\n\n"
        "## Injection\n\n### Description\nSQLi info.\n\n### Remediation\nUse params.\n\n"
        "## Broken Access Control\n\n### Description\nIDOR info.\n\n"
        "```bash\n# comment inside code block should not be a heading\necho hi\n```\n\n"
        "# Appendix\n\nAppendix notes.\n"
    )

    def test_parse_ignores_headings_in_code_fences(self) -> None:
        doc = parse_markdown_sections(self.SAMPLE_MD)
        titles = [s.title for s in doc.sections]
        self.assertNotIn("comment inside code block should not be a heading", titles)
        self.assertEqual(
            titles,
            [
                "Executive Summary",
                "Findings",
                "Injection",
                "Description",
                "Remediation",
                "Broken Access Control",
                "Description",
                "Appendix",
            ],
        )

    def test_format_section_tree_shows_hierarchy(self) -> None:
        doc = parse_markdown_sections(self.SAMPLE_MD)
        tree = format_section_tree(doc)
        self.assertIn("1. # Executive Summary", tree)
        self.assertIn("2. # Findings", tree)
        self.assertIn("├── ## Injection", tree)
        self.assertIn("└── ## Broken Access Control", tree)

    def test_reorder_and_remove_subtrees(self) -> None:
        doc = parse_markdown_sections(self.SAMPLE_MD)
        # Move Broken Access Control (index 5) up before Injection (index 2)
        new_idx = move_section_up(doc, 5)
        self.assertEqual(new_idx, 2)
        self.assertEqual(doc.sections[2].title, "Broken Access Control")
        self.assertEqual(doc.sections[3].title, "Description")
        self.assertEqual(doc.sections[4].title, "Injection")

        # Move Executive Summary (index 0) down after Findings (index 1)
        moved_exec = move_section_down(doc, 0)
        self.assertIsNotNone(moved_exec)
        self.assertEqual(doc.sections[0].title, "Findings")

        # Cannot move Findings into its own child
        with self.assertRaises(ValueError):
            move_section_subtree(doc, 0, 1, position="before")

        # Remove Findings subtree removes Findings and its h2/h3 children
        removed = remove_section_subtree(doc, 0)
        self.assertEqual(len(removed), 6)
        self.assertEqual([s.title for s in doc.sections], ["Executive Summary", "Appendix"])

        # Insert custom section
        insert_sections(doc, [Section(level=2, title="Scope", body="In scope.")], 1)
        rendered = render_markdown(doc)
        self.assertIn("## Scope\n\nIn scope.", rendered)


class LatexCompilerTests(unittest.TestCase):
    def test_inline_escaping_and_formatting(self) -> None:
        converted = convert_inline(
            "Check **100% of** `user_id` & [OWASP](https://owasp.org/#top) *now*."
        )
        self.assertIn(r"\textbf{100\% of}", converted)
        self.assertIn(r"\texttt{user\_id}", converted)
        self.assertIn(r"\&", converted)
        self.assertIn(r"\href{https://owasp.org/\#top}{OWASP}", converted)
        self.assertIn(r"\textit{now}", converted)

    def test_block_elements_and_full_compile(self) -> None:
        md = (
            "# Findings\n\n"
            "## Injection\n\n"
            "- **Severity:** `Critical`\n"
            "- **Details:**\n"
            "  1. Step one\n"
            "  2. Step two\n\n"
            "| Asset | Risk |\n"
            "| --- | --- |\n"
            "| /api/login | High |\n\n"
            "> Quote block\n\n"
            "```python\ndef test():\n    return 1\n```\n"
        )
        body = markdown_to_latex_body(md)
        self.assertIn(r"\section{Findings}", body)
        self.assertIn(r"\subsection{Injection}", body)
        self.assertIn(r"\begin{itemize}", body)
        self.assertIn(r"\begin{enumerate}", body)
        self.assertIn(r"\begin{tabular}{ll}", body)
        self.assertIn(r"\begin{quote}", body)
        self.assertIn(r"\begin{lstlisting}[language=Python]", body)

        full_tex = compile_markdown_to_latex(
            markdown_text=md,
            header_path=REPO_ROOT / "templates" / "latex_header.tex",
            footer_path=REPO_ROOT / "templates" / "latex_footer.tex",
            metadata={"TITLE": "Acme Q4 & Pentest", "CLIENT": "Acme Corp", "AUTHOR": "Red Team"},
        )
        self.assertIn(r"\documentclass", full_tex)
        self.assertIn(r"Acme Q4 \& Pentest", full_tex)
        self.assertIn(r"\end{document}", full_tex)

    def test_compile_populates_risk_assessment_from_vulnerability_severities(self) -> None:
        md = (
            "# Findings\n\n"
            "## Injection\n\n"
            "### Risk Level\n\n"
            "- **Severity:** Critical\n\n"
            "## Broken Access Control\n\n"
            "### Risk Level\n\n"
            "- **Severity:** `High`\n\n"
            "## Cross Site Scripting (XSS)\n\n"
            "### Risk Level\n\n"
            "- **Severity:** **Medium**\n\n"
            "## Unvalidated Redirects\n\n"
            "### Risk Level\n\n"
            "- **Severity:** Low (CVSS 3.1)\n\n"
            "## Miscellaneous\n\n"
            "### Risk Level\n\n"
            "- **Severity:** `[TODO: Critical / High / Medium / Low]`\n\n"
            "# Risk Assessment\n\n"
            "## Critical Severity Vulnerability\n\n"
            "## High Severity Vulnerability\n\n"
            "- Broken Access Control\n\n"
            "## Medium Severity Vulnerability\n\n"
            "## Low Severity Vulnerability\n"
        )

        extracted = extract_vulnerabilities_by_severity(md)
        self.assertEqual(
            extracted,
            {
                "critical": ["Injection"],
                "high": ["Broken Access Control"],
                "medium": ["Cross Site Scripting (XSS)"],
                "low": ["Unvalidated Redirects"],
            },
        )

        populated = populate_risk_assessment(md)
        self.assertEqual(populated.count("Broken Access Control"), 2)  # Findings + High (no duplicate)

        tex = compile_markdown_to_latex(
            markdown_text=md,
            header_path=REPO_ROOT / "templates" / "latex_header.tex",
            footer_path=REPO_ROOT / "templates" / "latex_footer.tex",
        )
        self.assertIn(
            "\\subsection{Critical Severity Vulnerability}\n\n"
            "\\begin{itemize}\n    \\item Injection\n\\end{itemize}",
            tex,
        )
        self.assertIn(
            "\\subsection{High Severity Vulnerability}\n\n"
            "\\begin{itemize}\n    \\item Broken Access Control\n\\end{itemize}",
            tex,
        )
        self.assertIn(
            "\\subsection{Medium Severity Vulnerability}\n\n"
            "\\begin{itemize}\n    \\item Cross Site Scripting (XSS)\n\\end{itemize}",
            tex,
        )
        self.assertIn(
            "\\subsection{Low Severity Vulnerability}\n\n"
            "\\begin{itemize}\n    \\item Unvalidated Redirects\n\\end{itemize}",
            tex,
        )
        self.assertNotIn("Miscellaneous\n\\end{itemize}", tex)

    def test_pentest_report_build_and_compile_with_glossary_and_summaries(self) -> None:
        vulns = load_vulnerabilities(REPO_ROOT / "vulnerabilities")
        chosen = [v for v in vulns if v.name in ("Broken Access Control", "Injection")]
        report = build_report(
            REPO_ROOT / "templates" / "pentest_sections.md",
            chosen,
            report_type="pentest",
        )

        # Required pentest sections and tables
        for required in (
            "# Document Control",
            "## Document Properties",
            "## Report Classification",
            "## Report Distribution",
            "## Version Control",
            "## Report Objectives",
            "## Scope of Work",
            "## Project Objectives",
            "## Assumptions",
            "## Timeline",
            "## Summary of Findings",
            "## Summary of Recommendations",
            "# References",
            "# Glossary",
            "# Appendix",
        ):
            self.assertIn(required, report)

        # References appears before Appendix
        self.assertLess(report.index("# References"), report.index("# Appendix"))

        # Each finding includes Impact, Likelihood, Risk Evaluation, and Recommendation
        self.assertIn("### Impact", report)
        self.assertIn("### Likelihood", report)
        self.assertIn("### Risk Evaluation", report)
        self.assertIn("### Recommendation", report)

        # Glossary & Summary of Recommendations populated from included vulnerabilities
        self.assertIn("**Broken Access Control:**", report)
        self.assertIn("**Insecure Direct Object Reference (IDOR):**", report)
        self.assertIn("**Injection:**", report)
        self.assertIn("- **Broken Access Control:**", report)

        # Fill in severities and verify LaTeX compilation updates Summary of Findings & Risk Assessment
        edited_md = report.replace(
            "- **Severity:** `[TODO: Critical / High / Medium / Low]`",
            "- **Severity:** Critical",
            1,
        )
        edited_md = edited_md.replace(
            "- **Severity:** `[TODO: Critical / High / Medium / Low]`",
            "- **Severity:** High",
            1,
        )
        tex = compile_markdown_to_latex(
            markdown_text=edited_md,
            header_path=REPO_ROOT / "templates" / "latex_header.tex",
            footer_path=REPO_ROOT / "templates" / "latex_footer.tex",
        )
        self.assertIn("Penetration Testing Report", tex)
        self.assertIn("Critical & 1 & Broken Access Control", tex)
        self.assertIn("High & 1 & Injection", tex)

    def test_images_and_list_of_illustrations_after_toc(self) -> None:
        md = (
            "# Findings\n\n"
            "## Injection\n\n"
            "![Telnet Banner](images/telnet_banner.png)\n\n"
            "![Severity Breakdown](images/risk_chart.png)\n\n"
            "![Open Ports Table](images/ports.png)\n\n"
            "Inline ![Traffic Graph](images/traffic.png) view.\n"
        )
        tex = compile_markdown_to_latex(
            markdown_text=md,
            header_path=REPO_ROOT / "templates" / "latex_header.tex",
            footer_path=REPO_ROOT / "templates" / "latex_footer.tex",
        )

        # All images are included
        self.assertIn(r"\includegraphics[width=0.9\textwidth,height=0.7\textheight,keepaspectratio]{images/telnet_banner.png}", tex)
        self.assertIn(r"\includegraphics[width=0.9\textwidth,height=0.7\textheight,keepaspectratio]{images/risk_chart.png}", tex)
        self.assertIn(r"\includegraphics[width=0.9\textwidth,height=0.7\textheight,keepaspectratio]{images/ports.png}", tex)
        self.assertIn(r"\includegraphics[width=0.8\textwidth,keepaspectratio]{images/traffic.png}", tex)

        # List of Illustrations appears after \tableofcontents and includes chart/table/graph images only
        toc_pos = tex.index(r"\tableofcontents")
        loi_pos = tex.index(r"\section*{List of Illustrations}")
        sec_pos = tex.index(r"\section{Findings}")
        self.assertLess(toc_pos, loi_pos)
        self.assertLess(loi_pos, sec_pos)

        loi_block = tex[loi_pos:sec_pos]
        self.assertIn("Severity Breakdown", loi_block)
        self.assertIn("Open Ports Table", loi_block)
        self.assertIn("Traffic Graph", loi_block)
        self.assertNotIn("Telnet Banner", loi_block)
        self.assertNotIn("telnet", loi_block)


class EndToEndCLITests(unittest.TestCase):
    def test_cli_build_edit_and_compile_flows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            shutil.copytree(REPO_ROOT / "templates", workspace / "templates")
            shutil.copytree(REPO_ROOT / "vulnerabilities", workspace / "vulnerabilities")

            inputs = iter(
                [
                    # 1. Build new standard report: type '1', select item 1 & 7, done, name 'demo_report', pause
                    "1",
                    "1",
                    "1,7",
                    "d",
                    "demo_report",
                    "",
                    # 2. Edit report: choose report 1, add custom H1 section at end, save as 'demo_v2', pause
                    "2",
                    "1",
                    "a",
                    "1",
                    "1",
                    "Conclusion",
                    "Final summary text.",
                    "end",
                    "s",
                    "2",
                    "demo_v2",
                    "",
                    # 3. Compile to latex: choose report 2 (demo_v2.md), accept defaults, pause
                    "3",
                    "2",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    # 4. Build pentest report: type '2', select item 2, done, name 'pentest_demo', pause
                    "1",
                    "2",
                    "2",
                    "d",
                    "pentest_demo",
                    "",
                    # 5. Exit
                    "4",
                ]
            )

            cli = ReportCLI(base_dir=workspace)
            stdout = StringIO()
            with patch("builtins.input", side_effect=lambda _prompt="": next(inputs)), patch(
                "sys.stdout", stdout
            ):
                cli.run()

            report1 = workspace / "reports" / "demo_report.md"
            report2 = workspace / "reports" / "demo_v2.md"
            pentest_report = workspace / "reports" / "pentest_demo.md"
            tex_out = workspace / "reports" / "demo_v2.tex"

            self.assertTrue(report1.is_file())
            self.assertTrue(report2.is_file())
            self.assertTrue(pentest_report.is_file())
            self.assertTrue(tex_out.is_file())
            self.assertIn("# Conclusion", report2.read_text(encoding="utf-8"))
            self.assertIn(r"\section{Conclusion}", tex_out.read_text(encoding="utf-8"))
            pentest_text = pentest_report.read_text(encoding="utf-8")
            self.assertIn("# Document Control", pentest_text)
            self.assertIn("# Glossary", pentest_text)


if __name__ == "__main__":
    unittest.main()
