#!/usr/bin/env python3
"""Lightweight validation for bundled OpenClaw/Codex skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    try:
        raw = text.split("---\n", 2)[1]
    except IndexError as exc:
        raise ValueError("unterminated YAML frontmatter") from exc

    fields: dict[str, str] = {}
    for lineno, line in enumerate(raw.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"frontmatter line {lineno} is not key: value")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        fields[key] = value
    return fields


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill_dir}: missing SKILL.md"]

    try:
        fields = parse_frontmatter(skill_md)
    except ValueError as exc:
        return [f"{skill_md}: {exc}"]

    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not NAME_RE.match(name):
        errors.append(f"{skill_md}: invalid name {name!r}")
    if name and skill_dir.name != name:
        errors.append(f"{skill_md}: directory name does not match name {name!r}")
    if not desc:
        errors.append(f"{skill_md}: missing description")
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    if not root.exists():
        print(f"{root}: does not exist", file=sys.stderr)
        return 1

    errors: list[str] = []
    for skill_md in sorted(root.glob("*/SKILL.md")):
        errors.extend(validate_skill(skill_md.parent))

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

