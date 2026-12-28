from sys import exit, stderr

from cvbuilder.style import BLUE, CYAN, RED, YELLOW, style


def debug(msg: str):
    print(f"{style('[DEBUG]', CYAN)} {msg}", file=stderr)


def info(msg: str):
    print(f"{style('[INFO]', BLUE)} {msg}", file=stderr)


def warn(msg: str):
    print(f"{style('[WARN]', YELLOW)} {msg}", file=stderr)


def error(msg: str):
    print(f"{style('[ERROR]', RED)} {msg}", file=stderr)


def fatal(msg: str, code: int = 1):
    error(msg)
    exit(code)
