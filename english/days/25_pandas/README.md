[24 · Statistics](../24_statistics/README.md) · [Syllabus](../../README.md#syllabus) · [26 · Python web development](../26_python_web_development/README.md)

# 25 · Pandas

**DataFrames, selection and grouping**

In the day 23 environment run `python -m pip install pandas` for the example. Each DataFrame row represents a sale and each column a variable. Group by region, select the amount and sum each group. The challenge prepares records before loading.

## Predict the output

```python
import pandas as pd

sales = pd.DataFrame.from_records(
    [{"zone": "A", "amount": 2}, {"zone": "B", "amount": 4}, {"zone": "A", "amount": 3}]
)
print(sales.groupby("zone")["amount"].sum().to_dict())
```

<details>
<summary>Check your prediction</summary>

```text
{'A': 5, 'B': 4}
```

</details>

## Daily challenge

Prepare a list of dictionaries for DataFrame.from_records. Each pair supplies zone and amount. Skip None amounts and keep zeros.

[challenges/d25.py](../../challenges/d25.py)

```python
def records(rows): ...
```

<details>
<summary>Show a hint</summary>

Combine unpacking and a list comprehension. Pass the result to pd.DataFrame.from_records to check it.

</details>

```bash
python3 study.py 25
```

[Tests](../../tests/d25.py) · [Solution](../../solutions/d25.py)

## Review

How many rows remain after grouping by zone in the example?

<details>
<summary>Answer</summary>

Two, one per distinct zone. Both A amounts are added together.

</details>

**Optional practice** · [34 · CSV and money](../34_csv_and_money/README.md)

## Try your records with pandas

After solving the challenge run this from the English directory. Compare the result before and after the filter.

```python
import pandas as pd
from challenges.d25 import records

df = pd.DataFrame.from_records(records([("A", 2), ("A", None), ("B", 0), ("A", 3)]))
print(df.groupby("zone")["amount"].sum().to_dict())
print(df.loc[df["amount"] > 0, "zone"].tolist())
```

```text
{'A': 5, 'B': 0}
['A', 'A']
```

---

[24 · Statistics](../24_statistics/README.md) · [Syllabus](../../README.md#syllabus) · [26 · Python web development](../26_python_web_development/README.md)
