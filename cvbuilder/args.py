import argparse
from argparse import ArgumentParser
from pathlib import Path

from cvbuilder.constants import PROJECT, PROJECT_DESCRIPTION
from cvbuilder.localization import LOCALES
from cvbuilder.translation import LANGUAGES, get_system_language, translate
from cvbuilder.version import version

SYSTEM_LANGUAGE = get_system_language()


def _(text: str) -> str:
    return translate(text, "cli", SYSTEM_LANGUAGE)


# NOTE: Done to avoid a compilation step
argparse._ = _  # type: ignore[attr-defined]

PARSER = ArgumentParser(prog=PROJECT, epilog=f"{_(PROJECT_DESCRIPTION)} v{version}")

subparsers = PARSER.add_subparsers(
    dest="command",
    required=True,
)

# Docs
docs = subparsers.add_parser("docs", help=_("Show the schema documentation"))

fmt = docs.add_mutually_exclusive_group()

fmt.add_argument(
    "--markdown",
    dest="format",
    action="store_const",
    const="markdown",
    help=_("Render documentation as Markdown"),
)

fmt.add_argument(
    "--plain",
    dest="format",
    action="store_const",
    const="plain",
    help=_("Render documentation as Plaintext"),
)

docs.set_defaults(format="plain")

docs.add_argument(
    "-l",
    "--lang",
    dest="language",
    choices=LANGUAGES,
    default=SYSTEM_LANGUAGE,
    help=_("Language of the documentation (default: the system language)"),
)

# Build
build = subparsers.add_parser(
    "build",
    help=_("Build identities from one or more paths"),
)

build.add_argument(
    "paths",
    type=Path,
    nargs="+",
    help=_("One or more identity paths"),
)

build.add_argument(
    "-l",
    "--lang",
    dest="languages",
    action="append",
    choices=LOCALES,
    help=_("Only build this language; can be repeated (default: all in the identity)"),
)

# Check
subparsers.add_parser(
    "check",
    help=_("Check that the TeX packages used by the templates are installed"),
)

# Clean
clean = subparsers.add_parser(
    "clean",
    help=_("Remove generated artifacts"),
)

clean.add_argument(
    "-A",
    "--all",
    action="store_true",
    help=_("Remove all artifacts, including caches and intermediates"),
)
