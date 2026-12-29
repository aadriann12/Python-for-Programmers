[23 · Virtual environments](../23_virtual_environments/README.md) · [Syllabus](../../README.md#syllabus) · [25 · Pandas](../25_pandas/README.md)

# 24 · Statistics

**Mean, median and outliers**

The mean divides the total by the observation count. The median takes the middle sorted value or averages the central pair. Compare both after adding an extreme response time.

## Predict the output

```python
from statistics import mean, median

values = [10, 11, 12, 103]
print(mean(values), median(values))
```

<details>
<summary>Check your prediction</summary>

```text
34 11.5
```

</details>

## Daily challenge

Return mean and median as a pair for a numeric sequence. Return None for empty input.

[challenges/d24.py](../../challenges/d24.py)

```python
def summary(values): ...
```

<details>
<summary>Show a hint</summary>

Import mean and median from statistics.

</details>

```bash
python3 study.py 24
```

[Tests](../../tests/d24.py) · [Solution](../../solutions/d24.py)

## Review

Which measure changes less when 103 becomes 1003?

<details>
<summary>Answer</summary>

The median remains 11.5 because the middle two values stay unchanged.

</details>

**Optional practice** · [33 · Counting events](../33_counting_events/README.md)

---

[23 · Virtual environments](../23_virtual_environments/README.md) · [Syllabus](../../README.md#syllabus) · [25 · Pandas](../25_pandas/README.md)
