#!/usr/bin/env python3
"""Generate docs/<language>/schema.md, or verify them with --check.

Both also report translations that are missing, or that no longer match any text.
"""

import argparse
import ast
import sys
from collections import defaultdict
from pathlib import Path

from cvbuilder import translation

DOCS_DIR = Path(__file__).parent / "docs"

used: dict[str, set[str]] = defaultdict(set)
used["docs"] = {"Note", "Warning"}
translate = translation.translate


def track(text: str, section: str, language: str) -> str:
    used[section].add(text)
    return translate(text, section, language)


# NOTE: Has to be replaced before the modules that import it are loaded
translation.translate = track

import cvbuilder.args  # noqa: F401
from cvbuilder.docs import render
from cvbuilder.models.config import Config


def get_argparse_texts() -> set[str]:
    """Find the texts of argparse, as most are only looked up when they are shown."""
    tree = ast.parse(Path(argparse.__file__).read_text(encoding="utf-8"))
    return {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def main() -> int:
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        print(f"usage: {sys.argv[0]} [--check]", file=sys.stderr)
        return 2

    problems = []
    for language in translation.LANGUAGES:
        path = DOCS_DIR / language / "schema.md"
        content = render("markdown", Config, language) + "\n"
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        elif not path.exists() or path.read_text(encoding="utf-8") != content:
            problems.append(f"{path.relative_to(DOCS_DIR.parent)} is outdated")

    known = {"docs": used["docs"], "cli": used["cli"] | get_argparse_texts()}
    for language in translation.LANGUAGES:
        if language == translation.SOURCE_LANGUAGE:
            continue
        for section, messages in translation.get_messages(language).items():
            for text in sorted(used[section] - messages.keys()):
                problems.append(f"{language}: {section}: not translated: {text!r}")
            for text in sorted(messages.keys() - known[section]):
                problems.append(f"{language}: {section}: not used: {text!r}")

    print("\n".join(problems) or "Documentation is up to date", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
