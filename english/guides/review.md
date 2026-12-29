[Syllabus](../README.md#syllabus) · [Study guide](start.md)

# Review workshops

Solve each workshop in a practice file. Paste the checks below your function and run the file with Python. Fix the first failing assertion before comparing your implementation with the expandable solution.

## Workshop 1

**Access audit · Days 1–10**

Write `audit(names, permissions, required)` for parallel columns of unique names and granted permissions. Return only people missing permissions, mapping each name to a sorted list of missing permissions. Require equal column lengths.

```python
assert audit(["Ada", "Lin"], [["view"], ["view", "edit"]], ["edit", "view"]) == {
    "Ada": ["edit"]
}
assert audit([], [], ["view"]) == {}
assert audit(["Sol"], [[]], ["z", "a", "a"]) == {"Sol": ["a", "z"]}
try:
    audit(["Ada"], [], [])
except ValueError:
    pass
else:
    raise AssertionError("Rows were lost")
```

<details>
<summary>Solution and reasoning</summary>

```python
def audit(names, permissions, required):
    requirements = set(required)
    report = {}
    for name, current in zip(names, permissions, strict=True):
        missing = requirements - set(current)
        if missing:
            report[name] = sorted(missing)
    return report
```

Build requirements once, even if supplied as a generator. Subtract granted permissions to find what remains. Strict mode prevents silently dropping users.

</details>

Review [sets](../days/07_sets/README.md), [dictionaries](../days/08_dictionaries/README.md) and [iteration](../days/10_loops/README.md). Continue to [day 11](../days/11_functions/README.md).

## Workshop 2

**Sensor readings · Days 11–20**

Write a generator `readings(lines)` accepting strings in `sensor=integer` format. Allow surrounding whitespace. Skip missing separators, empty names and invalid integers. Keep negative numbers and zeros. Consumers may stop after one reading.

```python
assert list(readings([" a = -3 ", "b=0", "b=n/a", "=2", "missing"])) == [
    ("a", -3),
    ("b", 0),
]


def source():
    yield "x=5"
    raise AssertionError("Consumed more input than necessary")


assert next(readings(source())) == ("x", 5)
```

<details>
<summary>Solution and reasoning</summary>

```python
def readings(lines):
    for line in lines:
        name, separator, value = line.partition("=")
        name = name.strip()
        if not separator or not name:
            continue
        try:
            number = int(value)
        except ValueError:
            continue
        yield name, number
```

Partition always returns three fields. Integer conversion accepts surrounding spaces. Yield lets the second test consume only one row. An intermediate list would trigger the deliberate exception.

</details>

Review [exceptions](../days/17_exception_handling/README.md) and [generators](../days/31_generators/README.md). Continue to [day 21](../days/21_classes_and_objects/README.md).

## Final review

Before completing the [order report](../days/30_conclusions_and_final_project/README.md), check your understanding.

- [ ] Explain why zero-amount customers must appear.
- [ ] Distinguish broken JSON from valid documents with the wrong shape.
- [ ] Process a single-pass source without measuring its length.
- [ ] Explain why catching every exception around the application is risky.
- [ ] Add a [test](../tests/d30.py) for two names differing only in case.

Tomorrow, redo the harder workshop from memory. Next week, port a function from your usual language after writing three tests for it.
