"""One Line: The Moon's Review of Earth (v2).

Writes a single line, in the Moon's voice reviewing Earth, to
entry.txt inside the grader's output directory.
"""

import os
import sys

ENTRY = (
    "Four billion years on, I still keep your 12 visitors' footprints "
    "perfect, no wind since 1972; you keep not coming back."
)


def code_point_length(text):
    """Length in Unicode code points, the unit the 140-char gate uses."""
    return len(text)


def check_length(text):
    """The gate accepts 1 to 140 characters; reject anything outside."""
    count = code_point_length(text)
    if count < 1 or count > 140:
        raise ValueError(f"entry must be 1-140 characters, got {count}")
    return count


def check_text_shape(text):
    """One non-blank line that round-trips as UTF-8, as the gate requires."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return len(encoded)


def output_dir():
    """MAKEFUN_OUTPUT_DIR first, OUT_DIR as the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    check_length(ENTRY)
    check_text_shape(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
