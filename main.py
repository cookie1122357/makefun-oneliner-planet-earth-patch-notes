"""Planet Earth v2.0 Patch Notes — one sharp changelog line for the planet."""

import os

NOTE = "v2.0.1: Fixed a bug where Mondays lasted 40% longer than other days. Known issue: humans still can't find the off switch for meetings."
LIMIT = 180


def emit():
    line = NOTE.strip()
    if len(line) < 1 or len(line) > LIMIT or "\n" in line:
        raise SystemExit("patch note must be one line of 1-%d chars, got %d" % (LIMIT, len(line)))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    emit()
