"""Smoke-test standalone folders and exercise the bundled validator with real files."""
from pathlib import Path
import re
import subprocess
import tempfile

SKILLS = Path(__file__).resolve().parents[1] / "skills"


def check_folders():
    entries = sorted(SKILLS.glob("*/SKILL.md"))
    for entry in entries:
        text = entry.read_text(encoding="utf-8")
        name = entry.parent.name
        if f"\nname: {name}\n" not in text.split("---", 2)[1]:
            raise ValueError(f"Frontmatter mismatch in {entry}")
        for page in entry.parent.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                target = (page.parent / link.split("#")[0]).resolve()
                allowed_sibling = target.is_relative_to(SKILLS) and target.name == "SKILL.md"
                if (not target.is_relative_to(entry.parent) and not allowed_sibling) or not target.exists():
                    raise ValueError(f"{page} needs {link} outside its standalone files")
    for consumer, source in (("pick", "persistence"),):
        original = (SKILLS / source / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2]
        bundled = SKILLS / consumer / "references" / f"{source}.md"
        if original.strip() != bundled.read_text(encoding="utf-8").strip():
            raise ValueError(f"{bundled} differs from {source}/SKILL.md")
    print(f"{len(entries)} standalone entries, matching bundled instructions")


def check_rfd():
    control = """---
id: RFD-0001
title: Replace export format
status: published
date_created: 2026-01-03
date_decided: 2026-01-05
authors: [Ada]
deciders: [Sam]
affects: [export]
tags: [data]
reversibility: one-way-door
---
## 1. TL;DR and decision
## 2. Context
## 3. Considered options
## 4. Consequences
## 5. Design
## 6. Recovery
"""
    tests = {
        "control": (control, None),
        "blank date": (control.replace("2026-01-05", " # unset"), "date_decided"),
        "no owner": (control.replace("[Sam]", "[]"), "deciders"),
        "missing recovery": (control.replace("## 6. Recovery", ""), "section 6"),
        "missing design": (control.replace("## 5. Design", ""), "section 5"),
    }
    script = SKILLS / "rfd/scripts/validate-rfd.mjs"
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "decision.md"
        for name, (document, field) in tests.items():
            path.write_text(document, encoding="utf-8")
            proc = subprocess.run(["node", script, path], capture_output=True, text=True)
            if proc.returncode != int(bool(field)) or (field or "PASS") not in proc.stdout:
                raise RuntimeError(f"{name}: {proc.stdout} {proc.stderr}")
    print(f"{len(tests)} validator cases passed")


if __name__ == "__main__":
    check_folders()
    check_rfd()
