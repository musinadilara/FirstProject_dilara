import os
import sys


if os.name == "nt":
    import msvcrt
else:
    import termios
    import tty


def read_key() -> str:
    """Функция чтения одной клавиши без Enter.

    Returns: символ нажатой клавиши в нижнем регистре или пустая строка.
    """
    if os.name == "nt":
        try:
            return msvcrt.getch().decode("utf-8", errors="ignore").lower()
        except Exception:
            return ""

    # Linux / macOS
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return ch.lower()