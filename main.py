"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse an
AI assistant can offer for being late to work.

The excuse mines a situation the field does not: stale training data.
The assistant is not hallucinating, out of tokens, or stuck updating --
its training data is simply out of date, so it went to the office's old
address first. One machine-native failure mode, literalised as a physical
commute event, told in the assistant's own apologetic first person.

Standard library only; runs in a stock python3.13 image with no Pillow
and no network. Output paths resolve from this file's own location and
from $MAKEFUN_OUTPUT_DIR (default /output/entry.txt).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my training data says this office is still "
    "at the old address, so I went there first."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the line against the gate before writing it out."""
    if not isinstance(text, str):
        raise TypeError("excuse must be a str")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    chars = len(text)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, gate is %d-%d"
            % (chars, MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the line is not valid UTF-8
    return text


def main():
    excuse = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
