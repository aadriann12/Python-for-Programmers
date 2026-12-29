[01 · Introduction to Python](../01_introduction_to_python/README.md) · [Syllabus](../../README.md#syllabus) · [03 · Operators](../03_operators/README.md)

# 02 · Variables and built-in functions

**Assignment, types, conversion and defaults**

Assignment binds a name to an object. With `x = "0"` compare `type(x)`, `len(x)`, `int(x)` and `bool(x)`. Integer conversion parses digits. A truth test checks whether the string is empty.

## Practice · The disappearing zero

**When does zero mean something different from missing?**

Suppose zero disables retries. Confusing disabled with unspecified could resend a request against the customer's wishes. Decide which values count as missing before choosing a fallback. Here only None means unspecified.

## Predict the output

Ruby treats zero as true. PHP treats the string "0" as false. Try both in Python.

```python
print(0 or 20, bool([]), bool("0"))
```

<details>
<summary>Check your prediction</summary>

```text
20 False True
```

</details>

## Worked example

```python
for x in (None, 0, 2):
    by_truth = x or 3
    by_absence = 3 if x is None else x
    print(x, by_truth, by_absence)
```

Output

```text
None 3 3
0 3 0
2 2 2
```

The or operator evaluates its right operand only if the left is falsy. It returns an operand. A conditional expression puts the true branch before if. The annotation int or None in the signature describes the two accepted input types.

## Today's challenge

Return 20 only for None. Preserve zero.

Complete this definition in [challenges/d02.py](../../challenges/d02.py).

```python
def limit(value: int | None) -> int: ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d02 import limit

print(limit(0))
```

Expected output

```text
0
```

<details>
<summary>Show a hint</summary>

Use an explicit identity check. A truth test would discard zero.

</details>

```bash
python3 study.py 2
```

[Test cases](../../tests/d02.py) · [Reference solution](../../solutions/d02.py)



## Recall without looking

How do an empty list and the string "0" behave with or?

<details>
<summary>Check your answer</summary>

The list triggers the fallback. The string contains a character and survives.

</details>

**Go further.** Allow an empty greeting to disable messages while None restores the default.

[Python documentation](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

---

[01 · Introduction to Python](../01_introduction_to_python/README.md) · [Syllabus](../../README.md#syllabus) · [03 · Operators](../03_operators/README.md)
