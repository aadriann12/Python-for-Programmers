[14 · Higher-order functions](../14_higher_order_functions/README.md) · [Syllabus](../../README.md#syllabus) · [16 · Date and time](../16_date_and_time/README.md)

# 15 · Python type errors

**TypeError, conversion and validation**

Try `"3" + 2` and read the last error line. Choose between `int("3") + 2` and `"3" + str(2)`. The first returns 5 and the second returns text. An annotation performs neither conversion.

## Practice · Runtime types

**What does a type annotation guarantee?**

Annotations help editors and static analyzers. Python generally does not check function arguments against them at runtime. Validate actual JSON values at system boundaries. A boolean may slip through an integer check.

## Predict the output

Go treats booleans and integers separately. In Python compare membership in a type hierarchy with exact type identity.

```python
print(isinstance(True, int), type(True) is int)
```

<details>
<summary>Check your prediction</summary>

```text
True False
```

</details>

## Worked example

```python
def repeat(x: int) -> int:
    return x * 2


print(repeat(3))
print(repeat("3"))
print(True + 1, True == 1)
```

Output

```text
6
33
2 True
```

Multiplication repeats a string and arithmetic treats True as one. The isinstance function accepts subclasses. Checking the exact built-in type excludes booleans and other subclasses.

## Today's challenge

Accept only positive values of exact type int. Reject booleans and strings.

Complete this definition in [challenges/d15.py](../../challenges/d15.py).

```python
def is_id(x: object) -> bool: ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d15 import is_id

print(is_id(True))
```

Expected output

```text
False
```

<details>
<summary>Show a hint</summary>

Check type first so short-circuit evaluation avoids comparing text with zero.

</details>

```bash
python3 study.py 15
```

[Test cases](../../tests/d15.py) · [Reference solution](../../solutions/d15.py)



## Recall without looking

Why avoid converting IDs with int before validation?

<details>
<summary>Check your answer</summary>

It accepts numeric strings and booleans and truncates some fractional values.

</details>

**Go further.** Store True and 1 as keys in one dictionary. Investigate equality and hashing.

[Python documentation](https://docs.python.org/3/library/typing.html)

---

[14 · Higher-order functions](../14_higher_order_functions/README.md) · [Syllabus](../../README.md#syllabus) · [16 · Date and time](../16_date_and_time/README.md)
