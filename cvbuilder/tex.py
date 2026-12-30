import re
from os import environ
from pathlib import Path
from shutil import rmtree, which
from subprocess import CalledProcessError, TimeoutExpired, run

from jinja2 import Environment, PackageLoader, StrictUndefined, TemplateError

from cvbuilder.constants import PROJECT, TARGET_PREFIX
from cvbuilder.localization import get_locale
from cvbuilder.logs import debug, error, warn
from cvbuilder.models.config import Config
from cvbuilder.models.profiles.profiles import Profile

TEMPLATE_DIR = Path(__file__).parent / "templates"
DATA_HOME = Path(environ.get("XDG_DATA_HOME", ""))
if not DATA_HOME.is_absolute():  # Unset, or invalid according to the XDG spec
    DATA_HOME = Path.home() / ".local" / "share"
BUILD_PATH = DATA_HOME / PROJECT
COMPILER_PROG = "lualatex"
LOOKUP_PROG = "kpsewhich"
COMPILER_ARGS = (
    "-interaction=nonstopmode",
    "-halt-on-error",
)
CLEANABLE_EXTENSIONS = {".aux", ".log", ".out", ".toc", ".lof", ".lot"}
TEX_ABORT_MESSAGES = ("==> Fatal error occurred", "Emergency stop")
MISSING_PACKAGE_HINT = (
    "install the TeX package that provides it, "
    f"'{PROJECT} check' lists all that the templates are missing"
)
TEX_ERROR_HINTS = {
    ".sty' not found": MISSING_PACKAGE_HINT,
    ".cls' not found": MISSING_PACKAGE_HINT,
    "invalid character": "remove the control character from the text",
}
OVERFULL_TOLERANCE = 1.0  # In points, anything below is not noticeable

# NOTE: A template is a directory, with a main file that includes one per section
TEMPLATE_MAIN = "main.tex.j2"
DEFAULT_TEMPLATE = "compact"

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
    return re.sub(r"\\[#$%&_{}]|[#$%&_{}~^\\]", lambda m: escapes.get(m[0], m[0]), text)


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


def get_templates() -> list[str]:
    return sorted(f.parent.name for f in TEMPLATE_DIR.glob(f"*/{TEMPLATE_MAIN}"))


def get_tex_dependencies(template: str) -> list[str]:
    """List the class and package files that a template loads, in any condition."""
    # NOTE: Excludes Jinja delimiters
    tex = "\n".join(
        "".join(value for _, kind, value in ENV.lex(source) if kind == "data")
        for source in (
            f.read_text(encoding="utf-8")
            for f in sorted((TEMPLATE_DIR / template).rglob("*.tex.j2"))
        )
    )
    tex = re.sub(r"(?<!\\)%.*", "", tex)

    files = []
    for command, names in re.findall(
        r"\\(documentclass|LoadClass|usepackage|RequirePackage)"
        r"\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}",
        tex,
    ):
        extension = "cls" if command in ("documentclass", "LoadClass") else "sty"
        files.extend(
            f"{name.strip()}.{extension}" for name in names.split(",") if name.strip()
        )
    return list(dict.fromkeys(files))


def find_missing_dependencies(files: list[str]) -> list[str]:
    """Pick the files that the compiler would not be able to find."""
    if not files:
        return []
    try:
        r = run(
            [LOOKUP_PROG, f"-progname={COMPILER_PROG}", *files],
            # Files next to the user are not visible to the compiler either
            cwd=TEMPLATE_DIR,
            capture_output=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as e:
        raise CompilerCheckFailure(f"Could not find '{LOOKUP_PROG}' executable") from e
    except TimeoutExpired as e:
        raise CompilerCheckFailure(f"{LOOKUP_PROG} timed out after {e.timeout}s") from e
    except OSError as e:
        raise CompilerCheckFailure(f"Could not run '{LOOKUP_PROG}': {e}") from e

    # NOTE: Missing files are left out of the output
    found = {Path(line).name for line in r.stdout.splitlines()}
    missing = [file for file in files if file not in found]
    if r.returncode and not found and r.stderr.strip():
        raise CompilerCheckFailure(f"{LOOKUP_PROG} failed: {r.stderr.strip()}")
    return missing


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
        details.extend(
            f"hint: {hint}"
            for fragment, hint in TEX_ERROR_HINTS.items()
            if fragment in message
        )

        errors.append("\n\t  ".join([message, *details]))

    return errors or aborts[:1]


def parse_tex_warnings(output: str) -> list[str]:
    """Describe the problems that are visible in a successfully built document."""
    warnings = []
    lines = output.splitlines()
    for line, excerpt in zip(lines, [*lines[1:], ""]):
        if match := re.match(
            r"(?:Over|Under)full \\([hv])box \((?:badness )?([\d.]+)", line
        ):
            axis, amount = match.groups()
            if line.startswith("Overfull"):
                if float(amount) < OVERFULL_TOLERANCE:
                    continue
                direction = "wide" if axis == "h" else "high"
                message = f"Content is {float(amount):.1f}pt too {direction}"
            else:
                spacing = "horizontal" if axis == "h" else "vertical"
                message = f"Content leaves too much {spacing} space (badness {amount})"
            # Only horizontal boxes have an excerpt, mixed with font names and '[]'
            text = re.sub(r"\\TU/\S+ |\[\]", "", excerpt).strip()
            if text and axis == "h":
                message += f" near: {text[:60]}"
            elif location := re.search(r"at lines? (\d+)", line):
                message += f" at tex line {location[1]}"
            warnings.append(message)
        elif match := re.match(
            r"Missing character: There is no (.+ \(U\+\w+\)) in font", line
        ):
            warnings.append(f"Character {match[1]} is not in the font, it was left out")
    return list(dict.fromkeys(warnings))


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
                return
            error("Requested rerun on rerun, bad.")
        for warning in parse_tex_warnings(r.stdout):
            warn(warning)
    except CalledProcessError as e:
        reasons = parse_tex_errors(e.stdout) or ["No error message found"]
        raise CompilationFailure(
            f"Failed to compile the {name} profile - {COMPILER_PROG} returned "
            f"{e.returncode} (see '{p.with_suffix('.log')}'):\n\t- "
            + "\n\t- ".join(reasons)
        ) from e


def build(c: Config, p: Profile, language: str | None = None) -> Path:
    """Build a profile, already in the given language, and return the path of the resulting PDF."""
    try:
        BUILD_PATH.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise CompilationFailure(
            f"Could not create build directory at '{BUILD_PATH}': {e.strerror}"
        ) from e

    try:
        # TODO: Override this in the user data/configuration
        path = BUILD_PATH / p.target_path(language)
        with open(path, "w", encoding="utf-8") as file:
            file.write(
                ENV.get_template(f"{DEFAULT_TEMPLATE}/{TEMPLATE_MAIN}").render(
                    config=c, profile=p, locale=get_locale(language)
                )
            )
        compile(path, p.name)
        return path.with_suffix(".pdf")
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
