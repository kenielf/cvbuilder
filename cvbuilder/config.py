from pathlib import Path
from tomllib import TOMLDecodeError, load

from pydantic import ValidationError
from pydantic_core import ErrorDetails

from cvbuilder.localization import (
    LocalizationError,
    find_uneven_lists,
    get_languages,
    localize,
)
from cvbuilder.logs import debug, warn
from cvbuilder.models.config import Config


class ConfigError(Exception):
    pass


def parse_model_error(e: ErrorDetails):
    *parents, child = map(str, e["loc"])
    parent = ".".join(parents)
    full = child if not parent else f"{parent}.{child}"
    entry = e["input"]

    message = ""
    match e["type"]:
        case "missing":
            message = f"Missing mandatory '{child}' at {parent}: {entry}"
        case "extra_forbidden":
            message = f"Forbidden '{child}' with value '{entry}' at {parent}"
        case t if str(t).endswith("_type") or str(t).endswith("_parsing"):
            expected = t.split("_")[0]
            received = type(entry).__name__
            message = (
                f"Expected {expected} at {full}, got '{received}' ({entry}) instead"
            )
        case "literal_error":
            message = (
                f"Unsupported '{entry}' at {full}, expected {e['ctx']['expected']}"
            )
        case "value_error":
            message = f"{e['ctx']['error']} at {full}"
        case _:
            debug(f"Unknown error: {e['type']}")
            message = "Unknown"

    return message


def _config_error(f: Path, reasons: list[str]) -> ConfigError:
    if len(reasons) > 1:
        return ConfigError(
            f"Found multiple configuration errors in '{f.name}':"
            f"\n\t- {'\n\t- '.join(reasons)}"
        )
    return ConfigError(f"Found a configuration error in '{f.name}': {reasons[0]}")


def parse_config(f: Path) -> dict[str | None, Config]:
    """Parse a file into a configuration per language, or a single one under None."""
    if not f.exists():
        raise ConfigError(f"Cannot parse configuration: file '{f.name}' does not exist")

    with open(f, "rb") as file:
        try:
            data = load(file)
        except TOMLDecodeError as e:
            raise ConfigError(
                f"Cannot parse configuration: file '{f.name}' is malformed "
                f"(L#{e.lineno}, C#{e.colno})"
            ) from e

    try:
        localized = localize(data, get_languages(data))
    except LocalizationError as e:
        raise _config_error(f, e.reasons) from e

    configs: dict[str | None, Config] = {}
    # Problems outside of translations are found once per language
    reasons: dict[tuple, str] = {}
    for language, content in localized.items():
        try:
            configs[language] = Config.model_validate(content)
        except ValidationError as errors:
            for e in errors.errors():
                reasons.setdefault((e["type"], e["loc"]), parse_model_error(e))

    if reasons:
        raise _config_error(f, list(reasons.values()))

    for warning in find_uneven_lists(data):
        warn(f"{warning} (in '{f.name}')")
    return configs
