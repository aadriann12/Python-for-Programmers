[29 · Building APIs](../29_building_apis/README.md) · [Syllabus](../../README.md#syllabus)

# 30 · Conclusions and final project

**Integration, validation and review**

Bring together dictionaries, iterators, files, exceptions and JSON. Define acceptable records and rejection behavior first. Compare your implementation with the reference and complete the [final review](../../guides/review.md).

## Practice · Final project · Order report

**How do you turn orders into a reliable report?**

In JSON Lines every line is a separate document. One failure leaves the next record readable. Decode one line, validate its shape and types, then update totals only for valid orders. Keep one rejection counter.

## Predict the output

Compare JSON output with Python dictionary formatting. Look at quotation marks.

```python
import json

print(json.dumps({"Ana": 125}, sort_keys=True))
```

<details>
<summary>Check your prediction</summary>

```text
{"Ana": 125}
```

</details>

## Worked example

```python
import json

for line in ('{"amount": 0}', '{"amount": true}', "null", "broken"):
    try:
        item = json.loads(line)
    except json.JSONDecodeError:
        print("syntax")
        continue
    match item:
        case {"amount": n} if type(n) is int and n >= 0:
            print("valid amount", n)
        case _:
            print("structure or value")
```

Output

```text
valid amount 0
structure or value
structure or value
syntax
```

A zero amount creates a customer entry. Reject booleans despite their integer ancestry. A single pass processes the text with storage for distinct customers and the longest line. The CLI handles opening and closing files.

## Today's challenge

Process JSON Lines once. Require a string customer that is nonempty after stripping and an exact nonnegative integer amount in cents. Trim names, preserve case and sum by customer. Count each bad line once, including blanks and malformed JSON. Return a dictionary with totals and errors.

Complete this definition in [challenges/d30.py](../../challenges/d30.py).

```python
def report(lines): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d30 import report

print(report(['{"customer":"Ana","amount":50}', "broken"]))
```

Expected output

```text
{'totals': {'Ana': 50}, 'errors': 1}
```

<details>
<summary>Show a hint</summary>

Combine days 8, 15, 17 and 26. Normalize before grouping. Avoid counting a rejected line in two branches.

</details>

```bash
python3 study.py 30
```

[Test cases](../../tests/d30.py) · [Reference solution](../../solutions/d30.py)

### Test the complete application

Classify [the six orders](../../data/orders.jsonl) by hand. Ana's entries merge after trimming. Leo stays at zero. Lines 3, 4 and 6 fail because of type, syntax and sign respectively.

```bash
python3 cli.py data/orders.jsonl
```

Expected output

```json
{"errors": 3, "totals": {"Ana": 350, "Leo": 0}}
```

The [CLI](../../cli.py) uses your implementation by default. Add `--solution` to compare with the reference.

## Recall without looking

Why receive an iterable of lines instead of a path?

<details>
<summary>Check your answer</summary>

You can test with lists, iterators and memory streams, accept standard input and separate file access from data errors.

</details>

**Go further.** Add a strict CLI mode that reports the first rejected line number on stderr and exits with status 1. Preserve the default behavior.

[Python documentation](https://docs.python.org/3/library/json.html#json.loads)

---

[29 · Building APIs](../29_building_apis/README.md) · [Syllabus](../../README.md#syllabus)
