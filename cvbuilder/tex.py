import re
from os import environ
from pathlib import Path
from shutil import rmtree, which
from subprocess import CalledProcessError, TimeoutExpired, run

from jinja2 import Environment, PackageLoader, StrictUndefined, TemplateError

from cvbuilder.constants import PROJECT, TARGET_PREFIX
from cvbuilder.logs import debug, error
from cvbuilder.models.config import Config
from cvbuilder.models.profiles.profiles import Profile

TEMPLATE_DIR = Path(__file__).parent / "templates"
BUILD_PATH = Path(__file__).parent.parent / ".build"
COMPILER_PROG = "lualatex"
COMPILER_ARGS = (
    "-interaction=nonstopmode",
    "-halt-on-error",
)
CLEANABLE_EXTENSIONS = {".aux", ".log", ".out", ".toc", ".lof", ".lot"}
TEX_ABORT_MESSAGES = ("==> Fatal error occurred", "Emergency stop")
TEX_ERROR_HINTS = {
    r"a literal '#' must be written as '\#'": (
        "macro parameter character #",
        "Illegal parameter number",
    ),
    r"a literal '&' must be written as '\&'": ("alignment tab",),
    r"literal '$', '_' and '^' must be written as '\$', '\_' and '\^{}'": (
        "Missing $ inserted",
        "math mode",
        "Display math should end",
    ),
    r"check for an unbalanced '{' or '}', or a '%' not written as '\%'": (
        "File ended while scanning",
        "Paragraph ended before",
        "Too many }",
        "Extra }",
        r"Lonely \item",
        "Missing { inserted",
        "Missing } inserted",
    ),
    r"check the command name; a literal '\' must be written as '\textbackslash{}'": (
        "Undefined control sequence",
    ),
    "remove the control character from the text": ("invalid character",),
}
TOML_ESCAPE_NOTE = 'double each backslash inside a "..." TOML string'
DEFAULT_TEMPLATE = "compact.tex.j2"

TEX_ESCAPES = {
    **{char: f"\\{char}" for char in "#$%&_{}"},
    "\\": r"\textbackslash{}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}
# Links are typeset verbatim, characters they do not support are percent-encoded
TEX_URL_ESCAPES = {
    **{char: f"\\{char}" for char in "#%&_"},
    **{char: rf"\%{ord(char):02X}" for char in "$^{}\\"},
}


class RawTex(str):
    """Text that is already valid TeX, rendered without escaping."""


def _escape(text: str, escapes: dict[str, str]) -> str:
    # Characters that were already escaped by hand are kept as they are
    return re.sub(
        r"\\[#$%&_{}]|[#$%&_{}~^\\]", lambda m: escapes.get(m[0], m[0]), text
    )


def tex_escape(value: object) -> str:
    """Escape a rendered value, so that it is typeset literally."""
    if isinstance(value, RawTex):
        return value
    # Commands such as \item and \\ would take a leading '[' or '*' as an argument
    return re.sub(r"^\s*([\[*])", r"{\1}", _escape(str(value), TEX_ESCAPES))


def tex_url(value: str) -> RawTex:
    """Escape a value used as (part of) a link."""
    return RawTex(_escape(value, TEX_URL_ESCAPES))


ENV = Environment(
    loader=PackageLoader(PROJECT, "templates"),
    undefined=StrictUndefined,
    autoescape=False,
    finalize=tex_escape,
)
ENV.filters["tex_raw"] = RawTex
ENV.filters["tex_url"] = tex_url


class CompilerCheckFailure(Exception):
    pass


class CompilationFailure(Exception):
    pass


class CleanupFailure(Exception):
    pass


def tex_check():
    if not which(COMPILER_PROG):
        raise CompilerCheckFailure(f"Could not find '{COMPILER_PROG}' executable")


def _tex_context(lines: list[str]) -> list[str]:
    """Extract the readable source excerpts that follow a TeX error message."""
    context = []
    for line, rest in zip(lines, [*lines[1:], ""]):
        if match := re.match(r"(<argument> |l\.(\d+) )", line):
            # TeX breaks the excerpt where it stopped reading, and pads the
            # remainder on the next line up to about that column
            padding = rest[: len(line)]
            rest = rest[len(line) :] if padding.isspace() else rest.lstrip()
            text = line[match.end() :] + rest
            label = f"tex line {match[2]}" if match[2] else "near"
            context.append(f"{label}: {text.strip()}")
            if match[2]:
                break
    return context


def _tex_hint(message: str) -> str | None:
    """Suggest how to fix the identity file for a known TeX error message."""
    for hint, fragments in TEX_ERROR_HINTS.items():
        if any(fragment in message for fragment in fragments):
            return f"{hint} ({TOML_ESCAPE_NOTE})" if "\\" in hint else hint
    return None


def parse_tex_errors(output: str) -> list[str]:
    """Describe each error in the compiler output, with its context and a hint."""
    lines = output.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("!")]

    errors = []
    aborts = []
    for start, end in zip(starts, [*starts[1:], len(lines)]):
        message = lines[start].removeprefix("!").strip()
        if message.startswith(TEX_ABORT_MESSAGES):
            aborts.append(message)
            continue

        body = lines[start + 1 : end]
        # Packages continue long messages on lines prefixed with their name
        while body and (match := re.match(r"\([\w-]+\)\s{2,}(\S.*)", body[0])):
            message += f" {match[1].strip()}"
            body.pop(0)

        if message.startswith("Undefined control sequence"):
            for line in body:
                if match := re.search(r"(\\(?:[A-Za-z@]+|.))\s*$", line):
                    message = f"Undefined control sequence: {match[1]}"
                    break

        details = _tex_context(body)
        if start >= 2 and lines[start - 2].startswith("Runaway "):
            details.insert(0, f"near: {lines[start - 1].strip()}")
        if hint := _tex_hint(message):
            details.append(f"hint: {hint}")

        errors.append("\n\t  ".join([message, *details]))

    return errors or aborts[:1]


def compile(p: Path, name: str, is_rerun: bool = False):
    try:
        r = run(
            [COMPILER_PROG, *COMPILER_ARGS, p.name],
            cwd=BUILD_PATH,
            # Avoid line wraps
            env={**environ, "max_print_line": "1000"},
            capture_output=True,
            check=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
        if "Package rerunfilecheck Warning:" in r.stdout:
            if not is_rerun:
                debug("Compilation successful, but required rerun")
                compile(p, name, is_rerun=True)
            else:
                error("Requested rerun on rerun, bad.")
    except CalledProcessError as e:
        reasons = parse_tex_errors(e.stdout) or ["No error message found"]
        raise CompilationFailure(
            f"Failed to compile the {name} profile - {COMPILER_PROG} returned "
            f"{e.returncode} (see '{p.with_suffix('.log')}'):\n\t- "
            + "\n\t- ".join(reasons)
        ) from e


def build(c: Config, p: Profile):
    if not BUILD_PATH.exists():
        try:
            BUILD_PATH.mkdir()
        except PermissionError:
            raise CompilationFailure(
                f"Could not create build directory at '{BUILD_PATH}': permission error"
            )

    try:
        # TODO: Override this in the user data/configuration
        path = BUILD_PATH / p.target_path()
        with open(path, "w", encoding="utf-8") as file:
            file.write(ENV.get_template(DEFAULT_TEMPLATE).render(config=c, profile=p))
        compile(path, p.name)
    except CompilationFailure:
        raise
    except TemplateError as e:
        raise CompilationFailure(f"Template error in profile {p.name}: {e}") from e
    except TimeoutExpired as e:
        raise CompilationFailure(f"{COMPILER_PROG} timed out after {e.timeout}s") from e
    except OSError as e:
        raise CompilationFailure(f"I/O error while building {p.name}: {e}") from e


def cleanup(all: bool = False):
    if not BUILD_PATH.exists():
        return

    try:
        if all:
            if BUILD_PATH.is_symlink():
                raise CleanupFailure(
                    f"Refusing to remove '{BUILD_PATH}': it is a symlink"
                )
            rmtree(BUILD_PATH)
        else:
            for f in BUILD_PATH.glob(f"{TARGET_PREFIX}*"):
                if f.suffix in CLEANABLE_EXTENSIONS and not f.is_dir():
                    f.unlink(missing_ok=True)
    except OSError as e:
        raise CleanupFailure(f"Could not clean up '{BUILD_PATH}': {e}") from e
