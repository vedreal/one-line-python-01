"""Best One Line of Python: write the chosen one-liner to /output/entry.txt.

The line is the Luhn check: it validates a Visa card number in a single
expression. Double every second digit from the right; when the double
passes 9, subtract 9 (which is exactly when the digit is over 4, so the
branch `int(d) > 4` does the digit-sum step for free). If the total is a
multiple of 10, the number is valid. The Visa test number 4532015112830366
passes (prints True); changing its last digit to 7 fails (prints False).
"""

import os

LINE = (
    "print(sum((int(d)*2-9 if int(d)>4 else int(d)*2) if i%2 else int(d)"
    " for i,d in enumerate('4532015112830366'[::-1]))%10==0)"
    "  # Luhn check: is this Visa card number valid?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check against the gate: one line, 1 to 500 chars, valid Python.
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 500, f"entry is {len(written)} chars"
    compile(written.split("  #")[0], "<entry>", "exec")


if __name__ == "__main__":
    main()
