#!/usr/bin/env python3
"""
On-demand live security verifier powered by NVIDIA SkillSpector.

Usage:
  python scripts/verify_skill.py https://github.com/owner/repo
  python scripts/verify_skill.py https://github.com/owner/repo --full
  python scripts/verify_skill.py https://github.com/owner/repo --format json
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys


INSTALL_CMD = "uv tool install git+https://github.com/NVIDIA/skillspector.git"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a live NVIDIA SkillSpector security scan against a skill/MCP GitHub repo or local path."
    )
    parser.add_argument("target", help="GitHub repository URL, local directory, or SKILL.md path to scan.")
    parser.add_argument(
        "--full",
        action="store_true",
        help="Run full SkillSpector pipeline including LLM semantic analysis (default: fast local --no-llm static scan).",
    )
    parser.add_argument(
        "--format",
        choices=["terminal", "markdown", "json", "sarif"],
        default="markdown",
        help="Output format (default: markdown).",
    )
    args = parser.parse_args()

    binary = shutil.which("skillspector")
    if not binary:
        print("NVIDIA SkillSpector is not installed on this machine yet.\n")
        print("Install it once (requires Python 3.12+ and uv):")
        print(f"  {INSTALL_CMD}\n")
        print("Then run a live security scan before installing any skill:")
        print(f"  skillspector scan {args.target} --no-llm --format {args.format}")
        sys.exit(2)

    cmd = [binary, "scan", args.target, "--format", args.format]
    if not args.full:
        cmd.append("--no-llm")

    print(f"Running live NVIDIA SkillSpector scan: {' '.join(cmd)}\n", flush=True)
    result = subprocess.run(cmd)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
