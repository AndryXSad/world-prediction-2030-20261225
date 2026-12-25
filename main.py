"""Funniest One-Line World Prediction for 2030 entry.

Writes the single plain-text prediction to entry.txt in the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

LINE = (
    "In 2030, parents will ground teens by downgrading their AI tutor "
    "to the free tier: an ad between every algebra step, and the "
    "answer behind a paywall."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
