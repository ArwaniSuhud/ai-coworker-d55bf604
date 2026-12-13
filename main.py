"""AI Coworker One-Liner Sprint entry.

Writes a single funny line about working with an AI coworker to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Pure standard library; no network, no input files.
"""

import os

LINE = (
    "My AI coworker never steals my lunch—it renames it "
    "'legacy sandwich' and schedules its deprecation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly to the final path (no temp file + rename), then
    # make the file readable by the grader user with an explicit chmod.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
