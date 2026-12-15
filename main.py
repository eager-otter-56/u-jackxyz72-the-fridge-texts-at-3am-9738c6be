"""The Rotisserie Confession

make.fun entry for u-jackxyz72-the-fridge-texts-at-3am-9738c6be.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = (
    "We both know you\u2019re not slicing that apple. "
    "Grab the cold rotisserie chicken with your fingers and go back to bed."
)


def main() -> None:
    # Gate self-check: fail loudly rather than emit an invalid entry.
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars, gate is 1-160"
    # `or` also covers MAKEFUN_OUTPUT_DIR set to an empty string, which
    # would otherwise make makedirs("") raise.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # newline="" keeps the bytes exactly as written: UTF-8, no trailing
    # newline, curly apostrophe preserved.
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
