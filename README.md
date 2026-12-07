# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/vedreal/one-line-python-01/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/vedreal/one-line-python-01/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
competition on make.fun. `main.py` writes a single line of Python to
`/output/entry.txt`.

## The line

```python
print(sum((int(d)*2-9 if int(d)>4 else int(d)*2) if i%2 else int(d) for i,d in enumerate('4532015112830366'[::-1]))%10==0)  # Luhn check: is this Visa card number valid?
```

It prints `True`. It is the Luhn check: the algorithm that validates every
credit and debit card number in the world, in one expression.

How it works: walk the digits from the right, double every second one, and
when a double passes 9 subtract 9. Doubling a digit passes 9 exactly when
the digit is over 4, so the branch `int(d) > 4` does the digit-sum step for
free. If the total is a multiple of 10, the number is valid. The Visa test
number `4532015112830366` passes; changing its last digit to `7` fails.

## Why this line

Fifteen candidates were drafted, run, and scored against the judge rubric
in `candidates.md` (surprising and useful, surprise on first read, useful
beyond novelty, runs as written, tight). Luhn won at 24/25: it is the only
candidate that is surprising and useful at once, does a real job used by
every payment network, and is verified correct by hand and by test.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, then self-checks the gate
```

The entry is one line, 169 characters, valid Python, and prints `True`.
