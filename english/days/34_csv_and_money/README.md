[33 · Counting events](../33_counting_events/README.md) · [Syllabus](../../README.md#syllabus) · [35 · JSON and pattern matching](../35_json_and_pattern_matching/README.md)

# 34 · CSV and money

**How do you sum amounts when text contains commas?**

CSV fields can contain quoted delimiters and even newlines. DictReader understands quoting and uses the first row as field names. Convert amounts directly from strings to Decimal to avoid introducing binary floating-point approximations.

## Predict the output

Like Java BigDecimal, Decimal accepts text. Will both sums print identically?

```python
from decimal import Decimal

print(Decimal("0.1") + Decimal("0.2"), 0.1 + 0.2)
```

<details>
<summary>Check your prediction</summary>

```text
0.3 0.30000000000000004
```

</details>

## Worked example

```python
import csv
from decimal import Decimal
from io import StringIO

data = 'product,price\n"coffee, large",1.20\ntea,0.30'
for row in csv.DictReader(StringIO(data)):
    print(row["product"], Decimal(row["price"]) * 2)
```

Output

```text
coffee, large 2.40
tea 0.60
```

Decimal preserves trailing scale zeros in these products. Operations still follow the precision context. When reading disk CSV files specify encoding and open with newline set to the empty string. The start argument to sum determines the empty result.

## Today's challenge

Sum the amount column of a CSV with a header. Return Decimal even for zero rows.

Complete this definition in [challenges/d34.py](../../challenges/d34.py).

```python
def invoice(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d34 import invoice

print(invoice("amount\n0.10\n0.20"))
```

Expected output

```text
0.30
```

<details>
<summary>Show a hint</summary>

Start the sum with Decimal("0").

</details>

```bash
python3 study.py 34
```

[Test cases](../../tests/d34.py) · [Reference solution](../../solutions/d34.py)



## Recall without looking

Why does Decimal(0.1) differ from Decimal("0.1")?

<details>
<summary>Check your answer</summary>

The first receives an already approximated binary float. The second parses the written decimal directly.

</details>

**Go further.** Group invoices by currency. Decide when to round.

[Python documentation](https://docs.python.org/3/library/csv.html#csv.DictReader)

---

[33 · Counting events](../33_counting_events/README.md) · [Syllabus](../../README.md#syllabus) · [35 · JSON and pattern matching](../35_json_and_pattern_matching/README.md)
