from cvbuilder.docs.formatter import FormatterMap
from cvbuilder.style import BOLD, CYAN, DIM, GREEN, ITALIC, YELLOW, style

FORMATTER: FormatterMap = {
    "class_": lambda cls: style(cls.__name__, BOLD, CYAN),
    "anchor": lambda cls: style(f"#{cls.__name__.lower()}", DIM),
    "section": lambda title: f"\n{style(title, BOLD)}",
    "subsection": lambda title: style(title, ITALIC),
    "field": lambda name, type_str: (
        f"  {style(name, BOLD, GREEN)}: {style(type_str, ITALIC, YELLOW)}"
    ),
    "field_meta": lambda text: f"    {style(text, DIM)}",
    "field_anchor": lambda name, see: f" {style(f'({see} {name})', DIM)}",
    "note": lambda label, text: f"{style(f'{label}:', BOLD)} {text}",
}
