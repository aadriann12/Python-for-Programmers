[08 · Dictionaries](../08_dictionaries/README.md) · [Syllabus](../../README.md#syllabus) · [10 · Loops](../10_loops/README.md)

# 09 · Conditionals

**Branches, short-circuiting and bounds**

An `if`, `elif` and `else` chain selects the first matching branch. Separate checks may run several branches. Put guards first, as in `xs and xs[0] > 0`.

## Practice · Chained comparisons

**Why can a valid Python index be invalid in your API?**

A list accepts −1 as its last position. A client might send that value accidentally. Validate at the boundary to prevent an unexpected negative index from selecting a real record.

## Predict the output

JavaScript may convert the first comparison result to a number. Python shares the middle operand between comparisons.

```python
print(0 <= -1 < 10, 0 <= 9 < 10)
```

<details>
<summary>Check your prediction</summary>

```text
False True
```

</details>

## Worked example

```python
names = ["Ada", "Lin", "Sol"]
for i in (-1, 0, 2, 3):
    if 0 <= i < len(names):
        print(i, names[i])
    else:
        print(i, "outside")
```

Output

```text
-1 outside
0 Ada
2 Sol
3 outside
```

The lower bound is inclusive and the upper bound exclusive. The second check is skipped when the first fails. Put cheap checks first. For integers this expression already returns a boolean.

## Today's challenge

Return whether an integer index is valid when negative positions are prohibited.

Complete this definition in [challenges/d09.py](../../challenges/d09.py).

```python
def valid(index, length): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d09 import valid

print(valid(-1, 3))
```

Expected output

```text
False
```

<details>
<summary>Show a hint</summary>

An empty collection has no valid positions.

</details>

```bash
python3 study.py 9
```

[Test cases](../../tests/d09.py) · [Reference solution](../../solutions/d09.py)



## Recall without looking

Does parenthesizing the first comparison preserve a chain?

<details>
<summary>Check your answer</summary>

No. It compares a boolean numerically with the upper bound. False is less than two, so even −1 could pass.

</details>

**Go further.** Write a half-open interval validator and test both boundaries.

[Python documentation](https://docs.python.org/3/reference/expressions.html#comparisons)

---

[08 · Dictionaries](../08_dictionaries/README.md) · [Syllabus](../../README.md#syllabus) · [10 · Loops](../10_loops/README.md)
