[06 · Tuples](../06_tuples/README.md) · [Syllabus](../../README.md#syllabus) · [08 · Dictionaries](../08_dictionaries/README.md)

# 07 · Sets

**Uniqueness, membership and operations**

Use `set(xs)` to deduplicate, `x in s` to look up and `s.add(x)` to insert. Union combines both sets. Iteration order carries no priority.

## Practice · Sets and permissions

**Which permissions are missing?**

Write down the policy first. Set difference keeps elements found only on the left. Intersection finds shared elements. The subset comparison checks whether everything on the left appears on the right.

## Predict the output

If you know HashSet or Set, compare difference with intersection. An empty set is written set() because {} creates a dictionary.

```python
print({1, 2} - {2, 3}, {1, 2} & {2, 3})
```

<details>
<summary>Check your prediction</summary>

```text
{1} {2}
```

</details>

## Worked example

```python
needed = {"read", "create"}
granted = {"read", "delete"}
print(needed <= granted)
print(sorted(needed - granted))
print(sorted(granted - needed))
```

Output

```text
False
['create']
['delete']
```

Swapping operands changes missing permissions to excess permissions. Sets remove duplicates and promise no display order. Sorting produces a reproducible list.

## Today's challenge

Return a sorted list of unique required permissions absent from current permissions.

Complete this definition in [challenges/d07.py](../../challenges/d07.py).

```python
def missing(required, current): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d07 import missing

print(missing(["view", "delete", "create"], ["view"]))
```

Expected output

```text
['create', 'delete']
```

<details>
<summary>Show a hint</summary>

Convert both inputs to sets before taking the difference.

</details>

```bash
python3 study.py 7
```

[Test cases](../../tests/d07.py) · [Reference solution](../../solutions/d07.py)



## Recall without looking

Why would symmetric difference be wrong?

<details>
<summary>Check your answer</summary>

It would include excess permissions too. Here it would request delete access unnecessarily.

</details>

**Go further.** Produce separate lists of shared, missing and excess permissions.

[Python documentation](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)

---

[06 · Tuples](../06_tuples/README.md) · [Syllabus](../../README.md#syllabus) · [08 · Dictionaries](../08_dictionaries/README.md)
