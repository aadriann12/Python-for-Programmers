[04 · Strings](../04_strings/README.md) · [Syllabus](../../README.md#syllabus) · [06 · Tuples](../06_tuples/README.md)

# 05 · Lists

**Indexing, mutation and copying**

Lists preserve order and allow duplicates. `xs.append(x)` adds an item while `xs.extend(ys)` consumes another collection. Both mutate and return None. Compare `xs.copy()` with `ys = xs`.

## Practice · Shared lists

**How do you build independent rows?**

A board needs one list per row. Repeating a single row puts the same reference into every position. In a comprehension, the expression on the left runs once per iteration. An underscore conventionally marks an unused counter.

## Predict the output

Swift arrays have value semantics. Count how often Python creates the inner list here.

```python
m = [[]] * 2
m[0].append(1)
print(m)
```

<details>
<summary>Check your prediction</summary>

```text
[[1], [1]]
```

</details>

## Worked example

```python
bad = [[0] * 2] * 3
good = [[0] * 2 for _ in range(3)]
bad[0][1] = 9
good[0][1] = 9
print(bad)
print(good)
```

Output

```text
[[0, 9], [0, 9], [0, 9]]
[[0, 9], [0, 0], [0, 0]]
```

Repeating the integer zero within one row is safe because integers are immutable. Assigning to a cell replaces one position in its row. Repeating the entire row shares the object being modified.

## Today's challenge

Build n independent empty lists. Change only the first.

Complete this definition in [challenges/d05.py](../../challenges/d05.py).

```python
def rows(n): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d05 import rows

print(rows(3))
```

Expected output

```text
[[], [], []]
```

<details>
<summary>Show a hint</summary>

Put the empty list inside the expression evaluated for each step of range(n).

</details>

```bash
python3 study.py 5
```

[Test cases](../../tests/d05.py) · [Reference solution](../../solutions/d05.py)



## Recall without looking

Will copying the outer board fix shared rows?

<details>
<summary>Check your answer</summary>

A shallow copy still holds the original inner references.

</details>

**Go further.** Build a 3 by 3 matrix and change its diagonal. Verify that exactly six zeros remain.

[Python documentation](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

---

[04 · Strings](../04_strings/README.md) · [Syllabus](../../README.md#syllabus) · [06 · Tuples](../06_tuples/README.md)
