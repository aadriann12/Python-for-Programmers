[16 · Date and time](../16_date_and_time/README.md) · [Syllabus](../../README.md#syllabus) · [18 · Regular expressions](../18_regular_expressions/README.md)

# 17 · Exception handling

**try, except, else, finally and raise**

Isolate the risky operation in `try`. Catch specific errors with `except`, handle success in `else` and reserve `finally` for cleanup. Use `raise` to signal a contract violation.

## Practice · Precise exception handling

**Which exceptions belong in your contract?**

Malformed text is expected in a form. Receiving a list where another component promised a string may indicate a programming defect. ValueError and TypeError separate these cases. Catch close to the failing operation.

## Predict the output

JavaScript parseInt may accept a prefix. Python int needs a valid full representation. What about whitespace?

```python
print(int(" 42 "))
```

<details>
<summary>Check your prediction</summary>

```text
42
```

</details>

## Worked example

```python
for item in ("17", "17px", None):
    try:
        number = int(item)
    except ValueError:
        print("format")
    except TypeError:
        print("type")
    else:
        print("valid", number)
```

Output

```text
valid 17
format
type
```

The else clause runs after a successful try. Its errors bypass the preceding handlers. Raise a new error from the original exception when adding context.

## Today's challenge

Return int(text) or None for malformed text. Let TypeError propagate for None.

Complete this definition in [challenges/d17.py](../../challenges/d17.py).

```python
def number(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d17 import number

print(number("42px"))
```

Expected output

```text
None
```

<details>
<summary>Show a hint</summary>

Only one of the two handlers belongs in the challenge.

</details>

```bash
python3 study.py 17
```

[Test cases](../../tests/d17.py) · [Reference solution](../../solutions/d17.py)



## Recall without looking

Why is catching Exception too broad here?

<details>
<summary>Check your answer</summary>

It would hide wrong input types and other defects best investigated upstream.

</details>

**Go further.** Use enumerate to report malformed line numbers.

[Python documentation](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)

---

[16 · Date and time](../16_date_and_time/README.md) · [Syllabus](../../README.md#syllabus) · [18 · Regular expressions](../18_regular_expressions/README.md)
