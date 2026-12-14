"""The Funniest One-Line Late Excuse.

The joke: a tiny domestic object treated with full labour-relations
seriousness. Keys are specific, the picket line is the picture, and
the deadpan delivery does the rest. One sentence, well under the
160-character gate, short enough to win byte tie-breaks too.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late; my house keys unionised, "
    "and the spare refused to cross the picket line."
)
LIMIT = 160


def validate(text: str) -> str:
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be one non-empty line")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} gate")
    return text


def main() -> None:
    text = validate(EXCUSE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"{len(text)} chars / {len(text.encode())} bytes (gate {LIMIT})")


if __name__ == "__main__":
    main()
