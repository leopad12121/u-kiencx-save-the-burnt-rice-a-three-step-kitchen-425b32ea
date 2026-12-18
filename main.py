"""Save the Burnt Rice: A Three-Step Kitchen Rescue entry.

Writes the selected three-step rescue to
$MAKEFUN_OUTPUT_DIR/entry.txt. It was picked from drafted
candidates and revised once to fit the character gate.
"""

import os
from pathlib import Path

ENTRY = """1. Heat off. Never stir: spoon only the pale top rice into a clean bowl, leaving dark grains behind.
2. Cover with a damp towel 5 minutes; steam lifts the smoke smell without wetting grains.
3. Fluff with a fork, add butter or lemon, serve from the top - never scrape the pot."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected rescue"
    assert 1 <= len(written) <= 280, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
