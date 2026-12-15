import os
from pathlib import Path

MAX = 280
LINE = "Update: that five-minute patch is shipped! It only took three days, 47 files, and deleting the feature it was supposed to fix — but the button is now beautifully, confidently greyed out."

def main() -> None:
    assert 1 <= len(LINE) <= MAX, f"line is {len(LINE)} chars, max {MAX}"
    assert "\n" not in LINE and LINE.strip() == LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
