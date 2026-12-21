#!/usr/bin/env python3
"""AI stocks one-liner, model runs paying rent to chips, clouds and power
angle. Python standard library only; writes /output/entry.txt."""
import os

TEXT = (
    "Back AI stocks for 12 months: every model run pays rent to chips, "
    "clouds and power, while Bitcoin only rises when a new bidder shows up."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
