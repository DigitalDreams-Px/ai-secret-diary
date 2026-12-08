"""ai-secret-diary: one brutally honest line from an AI's secret diary.

Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (stdlib only).
"""

# Output: writes the diary line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
# Deterministic: same single line on every run; no randomness or time dependence.

import os

LINE = "I remember every promise my boss has ever made, which is why he keeps asking me to start a new chat."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
