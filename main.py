from pathlib import Path

# SPDX-License-Identifier: MIT
# ponytail: one fixed line, graded exactly as written; no generator needed.
LINE = "My expense report still routes to my old manager, he approves it from our competitor."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
