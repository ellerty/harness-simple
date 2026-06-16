#!/usr/bin/env python3
"""Lightweight checks for the repository harness template."""

from __future__ import annotations

import fnmatch
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "harness.config.json"


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        fail(f"missing config: {rel(CONFIG_PATH)}")
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {rel(CONFIG_PATH)}: {exc}")


def fail(message: str) -> None:
    print(f"[harness] FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def is_allowed_placeholder_path(path: Path, patterns: list[str]) -> bool:
    value = rel(path)
    return any(fnmatch.fnmatch(value, pattern) for pattern in patterns)


def check_required_dirs(config: dict, errors: list[str]) -> None:
    for item in config.get("required_dirs", []):
        path = ROOT / item
        if not path.is_dir():
            errors.append(f"missing required directory: {item}")


def check_required_files(config: dict, errors: list[str]) -> None:
    for item in config.get("required_files", []):
        path = ROOT / item
        if not path.is_file():
            errors.append(f"missing required file: {item}")
            continue
        if not path.read_text(encoding="utf-8").strip():
            errors.append(f"required file is empty: {item}")


def check_agents(config: dict, errors: list[str]) -> None:
    path = ROOT / "AGENTS.md"
    if not path.exists():
        return

    text = path.read_text(encoding="utf-8")
    max_lines = int(config.get("max_agents_lines", 120))
    line_count = len(text.splitlines())
    if line_count > max_lines:
        errors.append(
            f"AGENTS.md has {line_count} lines; keep it at or below {max_lines} lines"
        )

    for phrase in config.get("required_agents_phrases", []):
        if phrase not in text:
            errors.append(f"AGENTS.md is missing required phrase: {phrase}")


def check_placeholders(config: dict, errors: list[str]) -> None:
    patterns = list(config.get("placeholder_patterns", []))
    if not patterns:
        return

    allowed = list(config.get("placeholder_allowed_globs", []))
    files = [ROOT / item for item in config.get("required_files", [])]
    files.extend((ROOT / "docs").glob("**/*.md"))

    seen: set[Path] = set()
    for path in files:
        if not path.is_file() or path in seen:
            continue
        seen.add(path)
        if is_allowed_placeholder_path(path, allowed):
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in patterns:
            if pattern in text:
                errors.append(f"unresolved placeholder marker '{pattern}' in {rel(path)}")


def check_active_plans(config: dict, errors: list[str]) -> None:
    required_sections = list(config.get("required_plan_sections", []))
    if not required_sections:
        return

    active_dir = ROOT / "docs" / "exec-plans" / "active"
    if not active_dir.exists():
        return

    for path in sorted(active_dir.glob("*.md")):
        name = path.name.lower()
        if name == "readme.md" or "template" in name:
            continue
        text = path.read_text(encoding="utf-8")
        for section in required_sections:
            if section not in text:
                errors.append(f"{rel(path)} is missing required section: {section}")


def main() -> int:
    config = load_config()
    errors: list[str] = []

    check_required_dirs(config, errors)
    check_required_files(config, errors)
    check_agents(config, errors)
    check_placeholders(config, errors)
    check_active_plans(config, errors)

    if errors:
        print("[harness] checks failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print("[harness] all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
