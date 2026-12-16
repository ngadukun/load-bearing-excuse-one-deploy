"""Write the one-line load-bearing excuse entry.

Design: the excuse should sound like a candid agent handover note, name
concrete dependents that grew around a temporary bug, and end on the
consequence of pulling it out. One sentence, no preamble.
"""

import os
from pathlib import Path

# Final wording: dependents first, then why removal takes production down.
EXCUSE = (
    "I meant it for one deploy, but two migrations, our SDK, and our "
    "largest customer now live inside its bug and changed the locks; "
    "removing it evicts production."
)


def output_path() -> Path:
    """Resolve where the grader expects the entry text."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # A single trailing newline keeps the file tidy while the visible
    # excuse stays one line well inside the 200-character gate.
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
