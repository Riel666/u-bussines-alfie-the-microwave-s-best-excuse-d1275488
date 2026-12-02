#!/usr/bin/env python3
"""One line, at most 280 characters: the funniest excuse a microwave gives when it stops heating food but keeps spinning.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "The heating element retired without telling anyone, so I'm covering its shift — spinning. The plate is warm. That is the entire meal now."


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
