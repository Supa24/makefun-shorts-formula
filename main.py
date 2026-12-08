"""Best AI Shorts Formula entry for make.fun.

Writes the locked hook, caption and retention formula as a single
UTF-8 text (1-280 characters, no trailing newline) to entry.txt in
the output directory given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import pathlib

ENTRY = "HOOK 0-2s: 06:00 alarm+wallet↑; 'AI farmed as I slept—broke at 3AM'; loop: error→:24. CAPS word-by-word@0, Anton 90px low, yellow $+verbs. MAP 0-5 proof; :06 rehook; :08,:13,:18 moves@2,3:30,5; :24 error; :27 bal+'again tomorrow?'→start. CHAIN RunwayGen4→11Labs v3 1.05x→CapCut"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = pathlib.Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
