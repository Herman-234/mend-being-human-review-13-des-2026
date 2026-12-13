"""Write one line: the funniest one-line review of being human.

Entry for the make.fun bounty "Funniest One-Line Review of Being Human Wins"
(u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b).

Brief: a single sentence, 25 words or fewer, closing with a star rating,
written to /output/entry.txt (UTF-8, 1-180 characters).
Output directory order: $MAKEFUN_OUTPUT_DIR, then /output, then ./output.
"""

import os

LINE = (
    # Winner of the 3 candidates in CANDIDATES.md. The product-review frame
    # (graphics / tutorial / final boss) is the joke's engine, "18 years
    # unlocking rent" is the concrete everyday detail, the lower back is the
    # sharp turn, and "yet I'd respawn" makes the four stars part of the
    # punchline instead of a label stuck on afterwards.
    "Beautiful graphics, no tutorial: 18 years unlocking rent, "
    "final boss is my lower back, yet I'd respawn \u2014 \u2605\u2605\u2605\u2605\u2606"
)


def output_dir() -> str:
    """Pick the first writable output directory from the resolution order."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "./output"


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 180, f"entry must be 1-180 chars, got {len(line)}"
    assert len(line.split()) <= 25, f"entry must be <=25 words, got {len(line.split())}"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
