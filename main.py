"""One-line late excuse entry.

The gag treats a bunch of house keys as a workforce with full
labour-relations dignity: the keys unionised, and the spare would
not cross the picket line. Deadpan, specific, one sentence.
"""

import os

LINE = (
    "Sorry I'm late; my house keys unionised, "
    "and the spare refused to cross the picket line."
)
MAX_CHARS = 160


def check(text):
    assert text.strip() and "\n" not in text, "must be a single non-empty line"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars breaks the {MAX_CHARS} gate"
    return text


def emit(text, folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    text = check(LINE)
    emit(text, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(text)
    print(f"{len(text)} chars / {len(text.encode())} bytes (gate {MAX_CHARS})")


if __name__ == "__main__":
    main()
