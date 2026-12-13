"""Your Wallet's One-Line Yelp Review of Your Spending.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), where the grader reads it.
"""

import os

LINE = (
    "One star: 2 a.m. impulse buys, three subscriptions untouched "
    "since spring, and he still calls me 'the savings plan.'"
)


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
