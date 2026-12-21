#!/usr/bin/env python3
"""AI stocks one-liner, earnings growing into multiples angle.
Python standard library only; writes /output/entry.txt."""
import os

TEXT = (
    "AI stocks win the next 12 months: earnings can grow into today's "
    "multiples, while Bitcoin's price must be carried by belief alone."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
