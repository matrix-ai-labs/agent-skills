#!/usr/bin/env python3
"""Validate skills/*/SKILL.md and scan tracked files for sensitive data.

Standard library only. Exit code 0 = OK, 1 = problems found.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
SENSITIVE_RE = re.compile(
    r"(/Users/[A-Za-z0-9._-]+"
    r"|/home/[A-Za-z0-9._-]+/"
    r"|C:\\Users\\[A-Za-z0-9._-]+"
    r"|DEVELOPMENT_TEAM\s*=\s*\"?[A-Z0-9]{10}"
    r"|BEGIN [A-Z ]*PRIVATE KEY"
    r"|gh[pousr]_[A-Za-z0-9]{36}"
    r"|github_pat_[A-Za-z0-9_]{22,}"
    r"|sk-[A-Za-z0-9]{20,}"
    r"|AKIA[0-9A-Z]{16})"
)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse top-level scalar keys of a YAML frontmatter block (subset of YAML)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    data: dict[str, str] = {}
    key = None
    block: list[str] = []
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            if key is not None:
                data[key] = " ".join(block).strip()
            key, value = m.group(1), m.group(2).strip()
            block = [] if value in ("", ">", ">-", "|", "|-") else [value.strip("\"'")]
        elif key is not None and line.strip():
            block.append(line.strip())
    if key is not None:
        data[key] = " ".join(block).strip()
    return data


def check_skill(skill_md: Path) -> list[str]:
    rel = skill_md.relative_to(ROOT)
    errors: list[str] = []
    fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    if fm is None:
        return [f"{rel}: missing or unterminated YAML frontmatter"]
    for key in sorted(set(fm) - ALLOWED_KEYS):
        errors.append(f"{rel}: unknown frontmatter key '{key}'")
    name = fm.get("name", "")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{rel}: invalid name '{name}' (lowercase, digits, single hyphens, <= 64)")
    if name != skill_md.parent.name:
        errors.append(f"{rel}: name '{name}' must match directory '{skill_md.parent.name}'")
    desc = fm.get("description", "")
    if not desc or len(desc) > 1024:
        errors.append(f"{rel}: description must be 1-1024 chars (got {len(desc)})")
    if len(fm.get("compatibility", "")) > 500:
        errors.append(f"{rel}: compatibility must be <= 500 chars")
    for target in LINK_RE.findall(skill_md.read_text(encoding="utf-8")):
        if re.match(r"^([a-z]+:|#)", target):
            continue
        if not (skill_md.parent / target.split("#")[0]).exists():
            errors.append(f"{rel}: broken relative link '{target}'")
    return errors


def tracked_files() -> list[Path]:
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout
        return [ROOT / p for p in out.splitlines() if p]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def scan_sensitive() -> list[str]:
    errors: list[str] = []
    for path in tracked_files():
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for no, line in enumerate(text.splitlines(), 1):
            if SENSITIVE_RE.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{no}: possible sensitive data")
    return errors


def main() -> int:
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    errors: list[str] = [] if skills else ["no skills/*/SKILL.md found"]
    for skill_md in skills:
        errors.extend(check_skill(skill_md))
    errors.extend(scan_sensitive())
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if errors:
        return 1
    print(f"OK: {len(skills)} skill(s) valid, no sensitive patterns found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
