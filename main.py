# SPDX-License-Identifier: MIT
"""Works on My Machine: one excuse, the machine as bribed witness."""
# The joke: setup is a README, a dependency list, and forgiveness.
# The twist: the other machine has only finished stage one.
import os
from pathlib import Path
TEXT = (
    "It works on my machine because my machine has read the README, "
    "installed the three undocumented dependencies, and forgiven me. "
    "Yours has only reached the first stage: reading the README."
)
def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
