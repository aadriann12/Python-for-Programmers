[02 · Variables and built-in functions](../02_variables_and_built_in_functions/README.md) · [Syllabus](../../README.md#syllabus) · [04 · Strings](../04_strings/README.md)

# 03 · Operators

**Arithmetic, comparison and logic**

Use `**` for powers, `%` for remainder and `//` for floor division. Compare `2 ** 3` with `2 ^ 3`, which uses XOR. Combine comparisons with `and`, `or` and `not`.

## Practice · Division and remainder

**Which day contains the minute before midnight?**

When grouping events into fixed windows, the first window starts at zero and the preceding one ends at −1. The quotient identifies the window. With a positive divisor, divmod keeps the offset between zero and the window size minus one.

## Predict the output

Integer division in C and Java truncates toward zero. Python / produces a float for integers and // rounds down.

```python
print(-7 / 3, -7 // 3, -7 % 3)
```

<details>
<summary>Check your prediction</summary>

```text
-2.3333333333333335 -3 2
```

</details>

## Worked example

```python
for n in (-1, 0, 59, 60):
    hours, minutes = divmod(n, 60)
    print(n, hours, minutes, hours * 60 + minutes)
```

Output

```text
-1 -1 59 -1
0 0 0 0
59 0 59 59
60 1 0 60
```

The last column reconstructs the input. For −1, the calculation is −60 + 59. Truncating after division would give zero hours and converting large integers to floats can also lose precision.

## Today's challenge

Convert minutes from midnight into a tuple of relative day and minute within that day. Include negative times.

Complete this definition in [challenges/d03.py](../../challenges/d03.py).

```python
def clock(minutes): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d03 import clock

print(clock(-1))
```

Expected output

```text
(-1, 1439)
```

<details>
<summary>Show a hint</summary>

Change the divisor to the number of minutes in 24 hours.

</details>

```bash
python3 study.py 3
```

[Test cases](../../tests/d03.py) · [Reference solution](../../solutions/d03.py)



## Recall without looking

How would you split −61 seconds into minutes and seconds?

<details>
<summary>Check your answer</summary>

The result is (-2, 59), two minutes before the origin plus 59 seconds.

</details>

**Go further.** Verify reconstruction and the remainder bounds for every integer from −3000 through 3000.

[Python documentation](https://docs.python.org/3/library/functions.html#divmod)

---

[02 · Variables and built-in functions](../02_variables_and_built_in_functions/README.md) · [Syllabus](../../README.md#syllabus) · [04 · Strings](../04_strings/README.md)
