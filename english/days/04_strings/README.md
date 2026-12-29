[03 · Operators](../03_operators/README.md) · [Syllabus](../../README.md#syllabus) · [05 · Lists](../05_lists/README.md)

# 04 · Strings

**Unicode, methods, formatting and slices**

Strings are immutable. `name.strip().lower()` returns new text. Use `f"Hello, {name}"` for interpolation and `", ".join(names)` to combine strings. Slicing extracts segments.

## Practice · Text and slicing

**How can you mask a code without calculating offsets?**

A slice uses start, stop and step. Stop is excluded. Omitted bounds extend to the edge. For a positive step, the parts before and after index −2 cover the entire string without overlap, even on short inputs.

## Predict the output

Java and JavaScript index UTF-16 code units. Python counts Unicode code points and PHP strlen counts bytes.

```python
print(len("🐍"), "abcdef"[-3:], "abc"[::-1])
```

<details>
<summary>Check your prediction</summary>

```text
1 def cba
```

</details>

## Worked example

```python
for s in ("", "A", "AX", "CUSTOMER42"):
    prefix, tail = s[:-2], s[-2:]
    print(repr(prefix), repr(tail), prefix + tail == s)
```

Output

```text
'' '' True
'' 'A' True
'' 'AX' True
'CUSTOMER' '42' True
```

The repr function makes empty strings visible. Multiplication repeats a string. Remember that a single user-perceived character can span multiple code points.

## Today's challenge

Keep the last two characters visible. Replace each earlier character with an asterisk. Preserve short codes.

Complete this definition in [challenges/d04.py](../../challenges/d04.py).

```python
def mask(code): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d04 import mask

print(mask("ABC42"))
```

Expected output

```text
***42
```

<details>
<summary>Show a hint</summary>

Measure the sliced prefix to determine the mask length.

</details>

```bash
python3 study.py 4
```

[Test cases](../../tests/d04.py) · [Reference solution](../../solutions/d04.py)



## Recall without looking

Why does a slice starting at −2 work on a one-character string when indexing at −2 fails?

<details>
<summary>Check your answer</summary>

Slices clamp to available bounds. An index requires an element at that exact position.

</details>

**Go further.** Make the visible length configurable and test zero. Remember that negative zero equals zero.

[Python documentation](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)

---

[03 · Operators](../03_operators/README.md) · [Syllabus](../../README.md#syllabus) · [05 · Lists](../05_lists/README.md)
