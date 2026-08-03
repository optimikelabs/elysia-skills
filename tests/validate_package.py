#!/usr/bin/env python3
"""Small public-package validation for the curated ÉLYSIA skills repo."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "orchestration-multi-agents"
SKILL_MD = SKILL_DIR / "SKILL.md"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> int:
    if not SKILL_MD.is_file():
        fail("orchestration-multi-agents/SKILL.md is missing")

    content = read(SKILL_MD)
    match = re.match(r"^---\n(.*?)\n---\n?", content, flags=re.DOTALL)
    if not match:
        fail("SKILL.md has no valid YAML frontmatter block")

    frontmatter = yaml.safe_load(match.group(1))
    if not isinstance(frontmatter, dict):
        fail("frontmatter is not a mapping")
    if frontmatter.get("name") != "orchestration-multi-agents":
        fail("frontmatter name is incorrect")
    if frontmatter.get("metadata", {}).get("skill_structure") != "graph":
        fail("skill must declare metadata.skill_structure: graph")

    required_sections = (
        "## Quand l'utiliser",
        "## Routage rapide",
        "## Navigation",
        "## Contrat de sortie",
    )
    for heading in required_sections:
        if heading not in content:
            fail(f"missing required section: {heading}")

    for relative in (
        "references/luna-task-lane.md",
        "references/native-orchestration-contract.md",
        "scripts/inspect-agent-runtime.ps1",
        "agents/openai.yaml",
    ):
        if not (SKILL_DIR / relative).is_file():
            fail(f"missing package file: {relative}")

    linked_paths = re.findall(r"\[[^\]]*\]\(([^)]+)\)", content)
    for raw in linked_paths:
        if raw.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = (SKILL_DIR / raw.split("#", 1)[0]).resolve()
        if not target.is_file():
            fail(f"broken relative link: {raw}")

    corpus = "\n".join(read(path) for path in SKILL_DIR.rglob("*") if path.is_file())
    private_patterns = (
        re.compile(r"C:\\\\Users\\\\[^\\\\]+", re.IGNORECASE),
        re.compile(r"[A-Z]:\\\\OBSIDIAN(?:\\\\|$)", re.IGNORECASE),
        re.compile(r"[A-Z]:\\\\Mes Vibes Programmes(?:\\\\|$)", re.IGNORECASE),
        re.compile(r"/mnt/[a-z]/", re.IGNORECASE),
    )
    for pattern in private_patterns:
        if pattern.search(corpus):
            fail(f"private local path found: {pattern.pattern}")

    print("PASS: public orchestration package is structurally valid and free of known local paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
