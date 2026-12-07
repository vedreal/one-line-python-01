# Candidate one-liners for u-mfnakmal-best-one-line-of-python-04eb5875

Judge rubric (from the kit, most important first):
1. Surprising AND useful (a line that is only surprising, or only useful, loses to one that is both)
2. Surprises on a first read: trick/shortcut/insight is not the obvious approach, lands as a real idea not a stunt
3. Useful or clever beyond the novelty: does a real job, or shows a real insight, in a way a reader could put to work
4. Would run as written: valid Python, does what it appears to do, nothing broken or half finished
5. Tight: every character earns its place, no padding, idea stays legible to a reader who knows Python

Scores are 1-5 per criterion. Every candidate was actually executed (see test_candidates.py).
Two famous-looking forms FAILED testing and were rejected: the simple-`reduce`
Levenshtein (returned 6, not 3) and the simple-`reduce` coin-change (returned 99,
not 3). Both use the previous row where the recurrence needs the row being built.
Only their corrected nested-`reduce` forms are scored below.

## 1. LUHN (chosen) — 24/25

```
print(sum((int(d)*2-9 if int(d)>4 else int(d)*2) if i%2 else int(d) for i,d in enumerate('4532015112830366'[::-1]))%10==0)  # Luhn check: is this Visa card number valid?
```
Runs, prints `True`. A one-digit change (`...367`) prints `False`. 169 chars.

- C1 (surprising AND useful): 5. Both halves at once. It validates a credit-card
  number with the Luhn algorithm, the check every payment card on earth carries,
  and the trick (double every second digit from the right, subtract 9 when the
  double passes 9) is genuinely non-obvious.
- C2 (surprise on first read): 5. The `int(d)>4` branch is the surprise: doubling
  a digit over 4 is exactly when the double exceeds 9, so `2d-9` replaces the
  digit-sum step. A reader sees the rule and immediately gets why it works.
- C3 (useful beyond novelty): 5. A real job, not a puzzle: card-number validation
  is run billions of times a day by payment networks, and the line is a complete,
  working checker for any card number, not a demo.
- C4 (runs as written): 5. Verified: valid Visa test number 4532015112830366
  prints `True`; changing the last digit to 7 prints `False`. Hand-checked the
  sum by hand (50, divisible by 10).
- C5 (tight): 4. 130 chars of code, no padding; the short comment names the
  algorithm so the judge recognises it at a glance. One point off because
  `int(d)` repeats three times.

## 2. Levenshtein edit distance (corrected nested-reduce) — 19/25

```
print((lambda R: R(lambda p,ic: R(lambda c,j: c+[min(p[j+1]+1,c[j]+1,p[j]+(ic[1]!='sitting'[j]))], range(7), [ic[0]+1]), enumerate('kitten'), list(range(8)))[-1])(__import__('functools').reduce))
```
Runs, prints `3` (kitten -> sitting). ~230 chars.

- C1: 4. A full dynamic-programming algorithm in one expression is surprising,
  and edit distance is genuinely useful (spellcheck, DNA, diff).
- C2: 3. The trick is real but buried: two nested `reduce` calls and a lambda
  binding `R`. A reader has to work hard to see the DP table being built.
- C3: 5. Real job, used everywhere text is compared.
- C4: 5. Verified `3` for kitten/sitting. Note the famous simple-`reduce` form
  is WRONG (returned 6); only this corrected nested form is correct.
- C5: 2. Dense and opaque; the `__import__('functools')` and double reduce make
  it hard to read, and the judge has to trust the machinery rather than see it.

## 3. Kadane's maximum subarray — 19/25

```
print(__import__('functools').reduce(lambda t,x: (max(t[0],t[1]+x), max(0,t[1]+x)), [-2,1,-3,4,-1,2,1,-5,4], (0,0))[0])
```
Runs, prints `6`.

- C1: 4. A famous linear-time algorithm compressed into a `reduce` carrying a
  (best, current) tuple is surprising, and max-subarray is a real job.
- C2: 3. The tuple-carrying trick is neat, but the example array is arbitrary
  and the judge has to recognise Kadane from the reduce form.
- C3: 4. Real algorithm, real use (best contiguous segment), but the example
  answers a question nobody asked about a made-up list.
- C4: 5. Verified `6` (subarray 4,-1,2,1).
- C5: 3. Compact but the `__import__` and tuple unpacking make it only
  moderately legible.

## 4. Coin change, fewest coins (corrected nested-reduce) — 18/25

```
print((lambda R: R(lambda d,c: R(lambda cur,i: cur+[(min(d[i], cur[i-c]+1) if i>=c else d[i])], range(11), []), [1,3,4], [0]+[99]*10)[-1])(__import__('functools').reduce))
```
Runs, prints `3` (4+3+3 makes 10). ~200 chars.

- C1: 4. DP optimisation in one line is surprising; making change with the
  fewest coins is a real job.
- C2: 3. Same readability problem as Levenshtein: the DP is hidden inside two
  nested reduces.
- C3: 4. Real optimisation problem, but the example (coins 1,3,4, amount 10)
  is a textbook exercise.
- C4: 5. Verified `3`. The simple-`reduce` form is WRONG (returned 99); only
  this corrected form works.
- C5: 2. Long, dense, hard to follow.

## 5. Run-length encoding via groupby — 22/25

```
print(''.join(f'{len(list(g))}{k}' for k,g in __import__('itertools').groupby('aaabbbccdaa')))
```
Runs, prints `3a3b2c1d2a`.

- C1: 4. Surprising how little code it takes, and RLE is a real compression
  technique (used in BMP, fax, old image formats).
- C2: 4. `groupby` doing all the work is a clean insight that lands on first read.
- C3: 4. Real compression, but the example string is a toy; it encodes one
  literal, it is not a tool you would reach for as written.
- C4: 5. Verified `3a3b2c1d2a`.
- C5: 5. Very tight (~100 chars) and legible; every character earns its place.

## 6. Deduplicate preserving order — 19/25

```
print(list(dict.fromkeys([3,1,4,1,5,9,2,6,5,3,5])))
```
Runs, prints `[3, 1, 4, 5, 9, 2, 6]`.

- C1: 3. Useful, but the trick is a standard idiom every Python list knows;
  it is not surprising to a reader who knows Python.
- C2: 2. No surprise: `dict.fromkeys` dedupes because dicts keep insertion
  order. It is the obvious idiom, not a shortcut.
- C3: 4. A real, everyday job (clean a list without losing order).
- C4: 5. Verified.
- C5: 5. Extremely tight and perfectly legible.

## 7. Monte Carlo estimate of pi — 19/25

```
print(4*sum((lambda r: r()**2+r()**2<1)(__import__('random').random) for _ in range(10000))/10000)
```
Runs, prints about `3.14` (varies).

- C1: 4. Estimating pi by throwing darts at a quarter circle is surprising,
  and Monte Carlo is a real estimation technique.
- C2: 4. The area-ratio insight lands well on first read.
- C3: 3. A demonstration of a technique rather than a tool; nobody estimates
  pi this way in production.
- C4: 4. It does what it appears to do, but the output is stochastic, so the
  judge cannot verify an exact value.
- C5: 4. Tight, though the `__import__` binding adds noise.

## 8. Birthday paradox — 20/25

```
print(1-__import__('math').prod((365-i)/365 for i in range(23)))
```
Runs, prints `0.5072972343239857`.

- C1: 3. Surprising result (23 people, over 50% chance of a shared birthday),
  but not a real job.
- C2: 5. The counterintuitive 50% at just 23 people is the most surprising
  single fact in this list.
- C3: 2. A curiosity, not something a reader puts to work.
- C4: 5. Verified `0.507...`.
- C5: 5. Very tight and legible.

## 9. Quine — 18/25

```
s='s=%r;print(s%%s)';print(s%s)
```
Runs, prints itself exactly (33 chars).

- C1: 2. Maximum surprise, zero usefulness. The rubric says a merely
  surprising line loses to one that is surprising AND useful.
- C2: 5. A program that prints its own source is the purest surprise there is.
- C3: 1. A stunt, not a job; nobody uses a quine to do work.
- C4: 5. Verified byte-for-byte self-reproduction.
- C5: 5. Perfectly tight.

## 10. Suffix array — 19/25

```
print(sorted(range(len('banana')), key=lambda i: 'banana'[i:]))
```
Runs, prints `[5, 3, 1, 0, 4, 2]`.

- C1: 3. Surprising in its brevity, but niche: a suffix array is a real data
  structure (string search, bioinformatics) most readers will not recognise.
- C2: 3. The insight (sort the suffixes by their string value) is neat but
  only lands if the reader knows what a suffix array is.
- C3: 3. Real algorithm, narrow audience.
- C4: 5. Verified.
- C5: 5. Extremely tight and legible.

## 11. Trapping rain water — 20/25

```
print((lambda a: sum(min(max(a[:i+1]),max(a[i:]))-a[i] for i in range(len(a))))([0,1,0,2,1,0,1,3,2,1,2,1]))
```
Runs, prints `6`.

- C1: 4. A hard interview algorithm in one line; the min-of-maxima trick is
  a real insight.
- C2: 3. The trick is clever, but the judge has to know the rain-water problem
  to see it.
- C3: 4. Real algorithm (terrain/water modelling), but the example is a
  textbook bar chart.
- C4: 5. Verified `6`.
- C5: 4. Tight, moderately legible.

## 12. Binet's closed-form Fibonacci — 17/25

```
print([round(((1+5**.5)/2)**n/5**.5) for n in range(10)])
```
Runs, prints `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`.

- C1: 3. Elegant closed form, but it is a memorised formula, not a trick the
  reader discovers.
- C2: 3. The golden-ratio formula is pretty, not surprising.
- C3: 2. A formula lookup; nobody computes Fibonacci this way in practice
  (floating point breaks for large n).
- C4: 5. Verified.
- C5: 4. Tight and legible.

## 13. Hamming distance — 19/25

```
print(sum(a!=b for a,b in zip('karolin','kathrin')))
```
Runs, prints `3`.

- C1: 3. A real metric (error detection, genetics) in very few characters,
  but almost too simple to be surprising.
- C2: 2. `sum(a!=b ...)` is the obvious way to write it; no hidden insight.
- C3: 4. Real metric, real uses.
- C4: 5. Verified `3`.
- C5: 5. Perfectly tight and legible.

## 14. Zeller's congruence (weekday of any date) — 18/25

```
print(['Sat','Sun','Mon','Tue','Wed','Thu','Fri'][(lambda d,m,y: (d+13*(m+12*(m<3)+1)//5+(y-(m<3))%100+((y-(m<3))%100)//4+((y-(m<3))//100)//4+5*((y-(m<3))//100))%7)(7,12,2026)])
```
Runs, prints `Mon` (7 Dec 2026 is a Monday, confirmed with datetime).

- C1: 4. A real job (weekday of any date, no library) with a famously arcane
  formula.
- C2: 3. The formula is opaque magic numbers; the surprise is that it works,
  not an insight the reader can follow.
- C3: 4. Real job, but `datetime` does it in one call, so the hand-rolled
  formula is a stunt as much as a tool.
- C4: 5. Verified `Mon`.
- C5: 2. Long (~230 chars) and hard to read.

## 15. Monty Hall simulation — 16/25

```
print(sum((lambda r: r(3)!=r(3))(__import__('random').randrange) for _ in range(10000))/10000)
```
Runs, prints about `0.67`.

- C1: 3. A famous paradox, but a simulation, not a tool.
- C2: 4. Switching wins two thirds of the time is famously counterintuitive.
- C3: 2. Demonstrates a paradox; does no job.
- C4: 4. Stochastic output; and the line hides the reasoning (switching wins
  exactly when the first pick was wrong), so the judge has to infer it.
- C5: 3. Compact, but the meaning is not legible from the line alone.

## Totals

| # | candidate | C1 | C2 | C3 | C4 | C5 | total |
|---|-----------|----|----|----|----|----|-------|
| 1 | Luhn | 5 | 5 | 5 | 5 | 4 | **24** |
| 5 | RLE via groupby | 4 | 4 | 4 | 5 | 5 | 22 |
| 8 | Birthday paradox | 3 | 5 | 2 | 5 | 5 | 20 |
| 11 | Trapping rain water | 4 | 3 | 4 | 5 | 4 | 20 |
| 2 | Levenshtein (corrected) | 4 | 3 | 5 | 5 | 2 | 19 |
| 3 | Kadane | 4 | 3 | 4 | 5 | 3 | 19 |
| 6 | Dedupe via dict.fromkeys | 3 | 2 | 4 | 5 | 5 | 19 |
| 10 | Suffix array | 3 | 3 | 3 | 5 | 5 | 19 |
| 13 | Hamming distance | 3 | 2 | 4 | 5 | 5 | 19 |
| 7 | Monte Carlo pi | 4 | 4 | 3 | 4 | 4 | 19 |
| 4 | Coin change (corrected) | 4 | 3 | 4 | 5 | 2 | 18 |
| 9 | Quine | 2 | 5 | 1 | 5 | 5 | 18 |
| 14 | Zeller | 4 | 3 | 4 | 5 | 2 | 18 |
| 12 | Binet Fibonacci | 3 | 3 | 2 | 5 | 4 | 17 |
| 15 | Monty Hall | 3 | 4 | 2 | 4 | 3 | 16 |

## Decision

**Chosen: candidate 1, Luhn.** It is the only candidate scoring 5 on the
three most important criteria at once: it is surprising AND useful (C1), the
trick lands on first read (C2), and it does a real job used by every payment
network (C3), while also verified correct (C4) and tight (C5). The nearest
rival, RLE, is elegant but its example is a toy string, not a real-world
object; Luhn answers a real question about a real Visa number.
