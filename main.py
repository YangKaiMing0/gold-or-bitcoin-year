"""Write the competition entry: one line on gold vs Bitcoin, one year out.

The line names Bitcoin, ties the pick to the supply-growth crossover and
falling real yields, and faces the crash risk head-on. It must stay within
the gate: 1 to 140 characters, a single line of plain text.
"""

import os

ENTRY = (
    "Bitcoin: issuance now trails gold's mine growth, "
    "so falling real yields favour the fixed 21M cap; "
    "a crash strikes first, but scarcity wins."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
