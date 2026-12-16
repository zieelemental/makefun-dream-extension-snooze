"""Excuse for hitting snooze, kept under the tight 120-char gate.

Beat-by-beat strategy:
1. Deny the plain act ("I didn't snooze the alarm") instead of using
   the tired "five more minutes" line.
2. Reframe it as a generous production decision: the dream gets an
   extension, like a show renewed for one episode.
3. Punchline: the scene being finished is one where I am already
   awake, so the delay is both lazy and oddly conscientious.
"""
import os
from pathlib import Path

ENTRY = (
    "I didn't snooze the alarm; I gave my dreams a nine-minute extension "
    "to finish the scene where I'm already awake."
)

assert 1 <= len(ENTRY) <= 120, len(ENTRY)
assert "\n" not in ENTRY
# Tight gate, tighter line: no padding inside 120 characters.
assert ENTRY == ENTRY.strip() and "  " not in ENTRY


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
