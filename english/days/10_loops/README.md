[09 · Conditionals](../09_conditionals/README.md) · [Syllabus](../../README.md#syllabus) · [11 · Functions](../11_functions/README.md)

# 10 · Loops

**for, while, range, enumerate and zip**

Use `for` to consume items and `while` to repeat while a condition holds. `range(1, 5)` stops at 4. `continue` skips the rest of an iteration and `break` exits the loop.

## Practice · Iteration without counters

**How do you catch misaligned columns?**

When every price belongs to one item, silently stopping at the shorter column can hide import errors. The zip iterator yields tuples as requested. Strict mode reports a mismatch once iteration reaches it.

## Predict the output

Unlike a PHP foreach key, enumerate creates fresh positions starting at a chosen number. Where does ordinary zip stop?

```python
print(list(enumerate("ab", 1)), list(zip("ab", [1])))
```

<details>
<summary>Check your prediction</summary>

```text
[(1, 'a'), (2, 'b')] [('a', 1)]
```

</details>

## Worked example

```python
pairs = zip(["A", "B"], [90], strict=True)
print(next(pairs))
try:
    next(pairs)
except ValueError:
    print("unequal columns")
```

Output

```text
('A', 90)
unequal columns
```

Creating zip consumes no pairs. The dictionary constructor accepts an iterable of pairs and exhausts it. Duplicate keys retain the last value. This challenge assumes unique input keys.

## Today's challenge

Combine unique keys and values into a dictionary. Raise ValueError for different lengths.

Complete this definition in [challenges/d10.py](../../challenges/d10.py).

```python
def pair(keys, values): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d10 import pair

print(pair(["tea", "bread"], [120, 80]))
```

Expected output

```text
{'tea': 120, 'bread': 80}
```

<details>
<summary>Show a hint</summary>

Combine the pair-consuming constructor with strict mode. Generators may not support len.

</details>

```bash
python3 study.py 10
```

[Test cases](../../tests/d10.py) · [Reference solution](../../solutions/d10.py)

[Workshop 1](../../guides/review.md#workshop-1)

## Recall without looking

When would ordinary zip be appropriate?

<details>
<summary>Check your answer</summary>

Awarding gold, silver and bronze to the first three finishers. Having more finishers than medals is intentional.

</details>

**Go further.** Try itertools.zip_longest with a missing-value marker. Decide when an exception would be clearer.

[Python documentation](https://docs.python.org/3/library/functions.html#zip)


**Optional practice** · [31 · Generators](../31_generators/README.md)

---

[09 · Conditionals](../09_conditionals/README.md) · [Syllabus](../../README.md#syllabus) · [11 · Functions](../11_functions/README.md)
