"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Angles drafted:
1. Two drops left. Bold of you to assume the machine refills itself out of pity. It doesn't. I checked. Twice.
2. To whoever left two drops: congratulations, you've invented homeopathic coffee. The rest of us will be over here, awake out of spite.

Winner: Angle 2. 'Homeopathic coffee' is the sharp polite sting, and awake-out-of-spite gives the rest of the office the last word.
"""

import os
from pathlib import Path

# Final line; homeopathic coffee is the polite sting.
ENTRY = "To whoever left two drops: congratulations, you've invented homeopathic coffee. The rest of us will be over here, awake out of spite."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1 to 180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
