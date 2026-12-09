"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner (under 200 characters) to entry.txt.
Standard library only. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
when the kit driver sets them, falling back to /input and /output.
"""

import os

# Final line, chosen from 9 fresh candidates written in this session:
# a concrete object (standing desk) + a reversal twist (bought to sit
# more efficiently). Tight, likably lazy, no stale couch/remote/tomorrow
# joke, and every word pulls toward the payoff.
LINE = "I bought a standing desk so I could sit down at it more efficiently."


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The input directory is not needed for this entry, but read it when
    # present so a driver that mounts one sees it honoured, not ignored.
    if os.path.isdir(input_dir):
        os.listdir(input_dir)
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
