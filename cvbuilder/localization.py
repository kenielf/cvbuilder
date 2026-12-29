import re
from collections.abc import Iterator
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from tomllib import load
from typing import Any

LOCALE_DIR = Path(__file__).parent / "locales"
LOCALES = tuple(sorted(f.stem for f in LOCALE_DIR.glob("*.toml")))
DEFAULT_LOCALE = "en"


class LocalizationError(Exception):
    def __init__(self, reasons: list[str]):
        super().__init__("; ".join(reasons))
        self.reasons = reasons


@dataclass(frozen=True)
class Locale:
    """Built-in text and formats that a template needs for a language."""

    titles: dict[str, str]
    babel: str = ""
    tag: str = ""
    present: str = ""
    date: str = ""
    months: tuple[str, ...] = ()

    def format_date(self, value: str) -> str:
        """Format a YYYY-MM date; anything else is kept as it is written."""
        match = re.fullmatch(r"(\d{4})-(0[1-9]|1[0-2])", value)
        if not match or not self.months:
            return value
        return self.date.format(month=self.months[int(match[2]) - 1], year=match[1])


@cache
def get_locale(language: str | None) -> Locale:
    """Load a locale; without a language, only the default titles are set."""
    with open(LOCALE_DIR / f"{language or DEFAULT_LOCALE}.toml", "rb") as file:
        data = load(file)
    if language is None:
        return Locale(titles=data["titles"])
    return Locale(**{**data, "months": tuple(data["months"])})


def get_languages(data: dict[str, Any]) -> list[str]:
    """Read the languages declared by a raw configuration, if there are any."""
    meta = data.get("meta")
    if not isinstance(meta, dict) or "languages" not in meta:
        return []

    languages = meta["languages"]
    supported = ", ".join(LOCALES)
    if not isinstance(languages, list) or not languages:
        raise LocalizationError(
            [f"Expected a list of languages at meta.languages (supported: {supported})"]
        )

    reasons = [
        f"Unsupported language '{language}' at meta.languages (supported: {supported})"
        for language in languages
        if language not in LOCALES
    ]
    if not reasons and len(set(languages)) != len(languages):
        reasons.append("Repeated language at meta.languages")
    if reasons:
        raise LocalizationError(reasons)
    return languages


def find_uneven_lists(node: Any, path: str = "") -> Iterator[str]:
    """Describe the translated lists that have more items in some languages."""
    if isinstance(node, list):
        children = enumerate(node)
    elif isinstance(node, dict):
        children = node.items()
        lists = {k: v for k, v in node.items() if k in LOCALES and isinstance(v, list)}
        if len({len(items) for items in lists.values()}) > 1:
            counts = ", ".join(f"{key} has {len(v)}" for key, v in lists.items())
            yield f"Different number of items at {path}: {counts}"
    else:
        return
    for key, child in children:
        yield from find_uneven_lists(child, f"{path}.{key}" if path else str(key))


def localize(data: dict[str, Any], languages: list[str]) -> dict[str | None, Any]:
    """Split a raw configuration into one without translations per language.

    A translation is a table with a value per language, and can be used in place of
    any value. Configurations without languages are returned under the None key.
    """
    reasons: list[str] = []

    def check(node: Any, path: str):
        if isinstance(node, list):
            children = enumerate(node)
        elif isinstance(node, dict):
            children = node.items()
            if any(key in LOCALES for key in node):
                if not languages:
                    raise LocalizationError(
                        [
                            f"Found a translation at {path}, but meta.languages is not set"
                        ]
                    )
                if missing := [key for key in languages if key not in node]:
                    reasons.append(
                        f"Missing {', '.join(missing)} translation at {path}"
                    )
                if extra := [key for key in node if key not in languages]:
                    reasons.append(
                        f"Unexpected '{"', '".join(extra)}' in the translation at {path}"
                    )
        else:
            return
        for key, child in children:
            check(child, f"{path}.{key}" if path else str(key))

    def resolve(node: Any, language: str) -> Any:
        if isinstance(node, list):
            return [resolve(child, language) for child in node]
        if isinstance(node, dict):
            if language in node:
                return resolve(node[language], language)
            return {key: resolve(child, language) for key, child in node.items()}
        return node

    check(data, "")
    if reasons:
        raise LocalizationError(reasons)
    if not languages:
        return {None: data}
    return {language: resolve(data, language) for language in languages}
