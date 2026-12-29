[32 · Objects and protocols](../32_objects_and_protocols/README.md) · [Syllabus](../../README.md#syllabus) · [34 · CSV and money](../34_csv_and_money/README.md)

# 33 · Counting events

**How do you count events and resolve ties?**

Counter avoids initializing and updating a dictionary by hand. It consumes the source once and keeps one count per distinct hashable value.

## Predict the output

Compare PHP array_count_values. Which two letters occur most often?

```python
from collections import Counter

print(Counter("banana").most_common(2))
```

<details>
<summary>Check your prediction</summary>

```text
[('a', 3), ('n', 2)]
```

</details>

## Worked example

```python
from collections import Counter

counts = Counter(iter(["south", "north", "north", "south"]))
print(counts["east"])
print(counts.most_common(2))
print(Counter().most_common(1))
```

Output

```text
0
[('south', 2), ('north', 2)]
[]
```

South wins the tie because it appeared first. A missing key returns zero. On empty input most_common returns an empty list. Each result pair contains the element followed by its count.

## Today's challenge

Return the most frequent event or None for empty input. Break ties by first appearance.

Complete this definition in [challenges/d33.py](../../challenges/d33.py).

```python
def most_frequent(events): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d33 import most_frequent

print(most_frequent(["north", "south", "south", "north"]))
```

Expected output

```text
north
```

<details>
<summary>Show a hint</summary>

Check that a pair exists before accessing its first field.

</details>

```bash
python3 study.py 33
```

[Test cases](../../tests/d33.py) · [Reference solution](../../solutions/d33.py)



## Recall without looking

Can you test whether a generator is empty by checking its truth value?

<details>
<summary>Check your answer</summary>

An exhausted generator remains truthy. Inspect the result of consuming it or use next with a sentinel.

</details>

**Go further.** Report the top three events and percentages. Handle empty input explicitly.

[Python documentation](https://docs.python.org/3/library/collections.html#collections.Counter)

---

[32 · Objects and protocols](../32_objects_and_protocols/README.md) · [Syllabus](../../README.md#syllabus) · [34 · CSV and money](../34_csv_and_money/README.md)
