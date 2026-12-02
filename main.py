"""Where the GPS finally gives up — make.fun entry.

One short line (1-200 characters) in the voice of a GPS that has been
ignored for seven turns and resigns on the spot: the driver is the
route now.
"""

import os

ENTRY = (
    "After the seventh ignored turn, I stopped recalculating. Walk toward "
    "the sun until you smell the sea. You are the route now. Good luck - "
    "GPS, signing off forever."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
