[12 · Modules](../12_modules/README.md) · [Syllabus](../../README.md#syllabus) · [14 · Higher-order functions](../14_higher_order_functions/README.md)

# 13 · List comprehensions

**Transformation, filtering and expressions**

Read `[x*x for x in range(6) if x % 2]` starting with the loop. The filter keeps 1, 3 and 5, producing 1, 9 and 25. Put a conditional expression before the loop to choose between two results per item.

## Practice · Comprehensions

**How do you translate filter and map?**

Start with a loop building a list. Identify its source, inclusion rule and appended expression. A comprehension writes the expression first, but still iterates and filters before evaluating it.

## Predict the output

If you use LINQ, locate Where and Select. The range starts at zero and excludes five.

```python
print([n * 2 for n in range(5) if n % 2])
```

<details>
<summary>Check your prediction</summary>

```text
[2, 6]
```

</details>

## Worked example

```python
rows = [{"price": 3}, {}, {"price": 0}]
prices = []
for row in rows:
    if "price" in row:
        prices.append(row["price"] * 100)
compact = [f["price"] * 100 for f in rows if "price" in f]
print(prices, compact)
```

Output

```text
[300, 0] [300, 0]
```

Testing key presence preserves zero prices. The challenge filters by a boolean flag instead. Keep a loop when you need several branches, intermediate names or error handling.

## Today's challenge

Return lowercase names of active users in input order. Skip missing active flags.

Complete this definition in [challenges/d13.py](../../challenges/d13.py).

```python
def active_names(users): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d13 import active_names

print(active_names([{"name": "ANA", "active": True}, {"name": "Sol"}]))
```

Expected output

```text
['ana']
```

<details>
<summary>Show a hint</summary>

Look up active with get. Only access name and call lower after filtering.

</details>

```bash
python3 study.py 13
```

[Test cases](../../tests/d13.py) · [Reference solution](../../solutions/d13.py)



## Recall without looking

How does a trailing if differ from an initial conditional expression?

<details>
<summary>Check your answer</summary>

A trailing condition filters items. An initial conditional expression chooses a value for each included item.

</details>

**Go further.** Build a dictionary mapping IDs to normalized names. Decide how to handle duplicates.

[Python documentation](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

---

[12 · Modules](../12_modules/README.md) · [Syllabus](../../README.md#syllabus) · [14 · Higher-order functions](../14_higher_order_functions/README.md)
