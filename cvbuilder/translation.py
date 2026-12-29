from functools import cache
from os import environ
from pathlib import Path
from tomllib import load

MESSAGES_DIR = Path(__file__).parent / "messages"
SOURCE_LANGUAGE = "en"
LANGUAGES = tuple(
    sorted({SOURCE_LANGUAGE, *(f.stem for f in MESSAGES_DIR.glob("*.toml"))})
)


@cache
def get_messages(language: str) -> dict[str, dict[str, str]]:
    """Load the translations of a language, which are keyed by the English text."""
    if language == SOURCE_LANGUAGE:
        return {"cli": {}, "docs": {}}
    with open(MESSAGES_DIR / f"{language}.toml", "rb") as file:
        return load(file)


def translate(text: str, section: str, language: str) -> str:
    """Translate a text, or keep it in English if there is no translation."""
    return get_messages(language)[section].get(text, text)


def get_system_language() -> str:
    """Pick a language from the environment, in the same way as gettext."""
    names = ("LC_ALL", "LC_MESSAGES", "LANG")
    locale = next((value for name in names if (value := environ.get(name))), "C")
    if locale.split(".")[0] in ("C", "POSIX"):
        return SOURCE_LANGUAGE
    for candidate in [*environ.get("LANGUAGE", "").split(":"), locale]:
        if (language := candidate[:2].lower()) in LANGUAGES:
            return language
    return SOURCE_LANGUAGE
