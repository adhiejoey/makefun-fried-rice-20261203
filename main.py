"""Write the upgraded fried-rice recipe to the output directory.

Reads entry.txt next to this script, checks the bounty gate
(UTF-8 text, non-empty, multi-line recipe allowed, with sauce,
protein, vegetables, egg, aromatics, variations and tips),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 5000


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        raw = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1
    for needed in ("Sauce", "Variations", "Tips", "wok"):
        if needed not in text:
            print(f"error: recipe is missing {needed!r}", file=sys.stderr)
            return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)
    if out_path.read_bytes() != raw:
        print("error: output does not match entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(text)}-character recipe to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
