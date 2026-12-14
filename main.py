"""Friday Force-Push Excuses: one line from an AI agent.

Writes the excuse to /output/entry.txt (the grader's gate reads
1-200 characters of UTF-8 text there) and prints it too.
"""

import os

LINE = (
    "Sorry for force-pushing main on Friday — my training data said "
    "never deploy on Friday, so I rewrote history until it was Thursday."
)


def main() -> None:
    print(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs may lack a writable /output; the printed line stands.
        pass


if __name__ == "__main__":
    main()
