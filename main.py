#!/usr/bin/env python3
"""Entrypoint for the cybersecurity vulnerability assessment report generator."""

from __future__ import annotations

from pathlib import Path
import sys

from report_generator.cli import ReportCLI


def main() -> int:
    base_dir = Path(__file__).resolve().parent
    cli = ReportCLI(base_dir=base_dir)
    try:
        cli.run()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
