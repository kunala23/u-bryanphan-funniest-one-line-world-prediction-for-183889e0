"""Funniest one-line world prediction for 2030 (make.fun entry).

Draft angle: eerily plausible domestic tech, not flying cars. The
joke should feel like a calendar invite from the near future.
Everyday life only: a relationship argument, outsourced twice.
The back half is the twist: the phones solve it behind their backs.
"""

import os

ENTRY = (
    "By 2030, couples will argue over whose AI assistant apologized "
    "first, while both phones quietly book the same couples therapist."
)


def main() -> None:
    # Grader reads /output/entry.txt; the env var only redirects tests.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
