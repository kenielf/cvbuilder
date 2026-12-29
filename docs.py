#!/usr/bin/env python3
"""Generate docs/<language>/schema.md, or verify them with --check."""

import sys
from pathlib import Path

from cvbuilder.docs import render, renderer
from cvbuilder.models.config import Config
from cvbuilder.translation import LANGUAGES, SOURCE_LANGUAGE, get_messages

DOCS_DIR = Path(__file__).parent / "docs"


def main() -> int:
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        print(f"usage: {sys.argv[0]} [--check]", file=sys.stderr)
        return 2

    used = {"Note", "Warning"}  # Labels are only looked up by models that need them
    translate = renderer.translate

    def track(text: str, section: str, language: str) -> str:
        used.add(text)
        return translate(text, section, language)

    renderer.translate = track

    problems = []
    for language in LANGUAGES:
        path = DOCS_DIR / language / "schema.md"
        content = render("markdown", Config, language) + "\n"
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        elif not path.exists() or path.read_text(encoding="utf-8") != content:
            problems.append(f"{path.relative_to(DOCS_DIR.parent)} is outdated")

    for language in LANGUAGES:
        if language == SOURCE_LANGUAGE:
            continue
        translated = get_messages(language)["docs"].keys()
        problems += [
            f"{language}: not translated: {t}" for t in sorted(used - translated)
        ]
        problems += [f"{language}: not used: {t}" for t in sorted(translated - used)]

    print("\n".join(problems) or "Documentation is up to date", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
