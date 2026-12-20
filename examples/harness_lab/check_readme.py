"""Verify the one runbook link used in the documentation exercise."""

from pathlib import Path
import re
import sys


def main():
    lab = Path(__file__).resolve().parent
    readme = (lab / "README.md").read_text(encoding="utf-8")
    targets = re.findall(r"\[runbook\]\(([^)]+)\)", readme)
    if targets != ["docs/runbook.md"] or not (lab / "docs/runbook.md").is_file():
        print(f"FAIL: expected one runbook link to docs/runbook.md, found {targets}")
        return 1
    print("PASS: README links to docs/runbook.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
