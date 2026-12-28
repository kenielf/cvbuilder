from os import getenv

# Only concerns color, other styles are kept: https://no-color.org/
USE_COLOR = not getenv("NO_COLOR")

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

RED, GREEN, YELLOW, BLUE, CYAN = (
    f"\033[{code}m" if USE_COLOR else "" for code in (31, 32, 33, 34, 36)
)


def style(text: str, *codes: str) -> str:
    prefix = "".join(codes)
    return f"{prefix}{text}{RESET}" if prefix else text
