[35 · JSON and pattern matching](../35_json_and_pattern_matching/README.md) · [Syllabus](../../README.md#syllabus) · [37 · Functions and decorators](../37_functions_and_decorators/README.md)

# 36 · SQLite parameters

**Where does a query end and its data begin?**

Write question-mark placeholders in fixed SQL and supply values separately to execute. The driver binds each value, including any embedded quotes. Calling fetchone returns a row or None when no rows remain.

## Predict the output

Compare PDO and JDBC. Does selecting one column return a bare integer?

```python
import sqlite3

db = sqlite3.connect(":memory:")
print(db.execute("SELECT ?", (42,)).fetchone())
db.close()
```

<details>
<summary>Check your prediction</summary>

```text
(42,)
```

</details>

## Worked example

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE sales (region TEXT, total INTEGER)")
    db.execute("INSERT INTO sales VALUES (?, ?)", ("south", 8))
    for region in ("south", "north"):
        row = db.execute(
            "SELECT SUM(total) FROM sales WHERE region = ?", (region,)
        ).fetchone()
        print(row)
```

Output

```text
(8,)
(None,)
```

An aggregate query without grouping returns one row even with no matches. Its first field will then be None. Use COALESCE around SUM for a zero default. The example closes its own connection. The challenge receives a caller-owned connection.

## Today's challenge

Sum amount for one exact customer in transactions(customer TEXT, amount INTEGER). Return zero if absent. Bind parameters and leave the connection open.

Complete this definition in [challenges/d36.py](../../challenges/d36.py).

```python
def balance(db, customer): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d36 import balance

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE transactions (customer TEXT, amount INTEGER)")
db.executemany("INSERT INTO transactions VALUES (?, ?)", [("Ana", 10), ("Ana", -3)])
print(balance(db, "Ana"))
db.close()
```

Expected output

```text
7
```

<details>
<summary>Show a hint</summary>

Pass (customer,) as the second argument. Return field zero of the result row.

</details>

```bash
python3 study.py 36
```

[Test cases](../../tests/d36.py) · [Reference solution](../../solutions/d36.py)



## Recall without looking

What does omitting the comma do?

<details>
<summary>Check your answer</summary>

Parentheses alone group an expression. A string might then supply one parameter per character.

</details>

**Go further.** Group totals by customer and order by decreasing amount.

[Python documentation](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)

---

[35 · JSON and pattern matching](../35_json_and_pattern_matching/README.md) · [Syllabus](../../README.md#syllabus) · [37 · Functions and decorators](../37_functions_and_decorators/README.md)
