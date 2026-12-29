from pydantic import BaseModel
from pydantic_core import PydanticUndefined

from cvbuilder.docs.formats.markdown import FORMATTER as MD
from cvbuilder.docs.formats.plain import FORMATTER as PLAIN
from cvbuilder.docs.formatter import FormatterMap
from cvbuilder.docs.types import format_type
from cvbuilder.translation import SOURCE_LANGUAGE, translate


def render(fmt: str, cfg, language: str = SOURCE_LANGUAGE) -> str:
    match fmt:
        case "markdown":
            return _render_model(cfg, MD, language)
        case "plain":
            return _render_model(cfg, PLAIN, language)
        case _:
            raise RuntimeError(f"Unknown format: {fmt}")


def _render_model(
    root: type[BaseModel],
    fmt: FormatterMap,
    language: str,
    seen: set[type[BaseModel]] | None = None,
) -> str:
    if seen is None:
        seen = set()

    if root in seen:
        return ""

    seen.add(root)

    def _(text: str) -> str:
        return translate(text, "docs", language)

    lines: list[str] = []
    submodels: set[type[BaseModel]] = set()

    # Model header
    lines.append(fmt["class_"](root))
    lines.append(fmt["anchor"](root))

    # Class documentation
    doc = getattr(root, "__documentation__", None)
    if doc and doc.get("text"):
        lines.append(_(doc["text"]))
    for key, label in (("note", "Note"), ("warn", "Warning")):
        if doc and doc.get(key):
            lines.append(fmt["note"](_(label), _(doc[key])))

    # Fields section
    lines.append(fmt["section"](_("Fields")))

    for name, field in root.model_fields.items():
        type_str, optional, refs = format_type(field.annotation)

        if optional:
            type_str += f" ({_("Optional")})"

        line = fmt["field"](name, type_str)

        for ref in refs:
            if ref is not root:
                line += fmt["field_anchor"](ref.__name__, _("see"))
                submodels.add(ref)

        lines.append(line)

        if field.description:
            lines.append(fmt["field_meta"](_(field.description)))

        if field.default not in (None, PydanticUndefined):
            lines.append(fmt["field_meta"](f"{_("Default")}: {field.default!r}"))

    # Nested models
    for sub in sorted(submodels, key=lambda c: c.__name__):
        lines.append("")
        lines.append(_render_model(sub, fmt, language, seen))

    return "\n".join(lines)
