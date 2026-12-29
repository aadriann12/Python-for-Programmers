[10 · Loops](../10_loops/README.md) · [Syllabus](../../README.md#syllabus) · [12 · Modules](../12_modules/README.md)

# 11 · Functions

**Parameters, returns and optional arguments**

`def` creates a function and `return` provides a result. Falling through returns None. Distinguish positional and keyword arguments. `*args` collects extra positions and `**kwargs` collects named arguments.

## Practice · Mutable defaults

**Why does a function remember earlier calls?**

Executing def creates a function and stores its defaults. If a default is a list, every call omitting that argument gets the same list. In a service this can mix records from separate requests. Allocate a new container inside the function when needed.

## Predict the output

JavaScript evaluates defaults at call time. Follow the Python list across two calls.

```python
def save(x, xs=[]):
    xs.append(x)
    return xs


print(save(1))
print(save(2))
```

<details>
<summary>Check your prediction</summary>

```text
[1]
[1, 2]
```

</details>

## Worked example

```python
def log(text, *, target=None):
    if target is None:
        target = []
    target.append(text)
    return target


inbox = []
print(log("A"), log("B"))
print(log("C", target=inbox) is inbox)
```

Output

```text
['A'] ['B']
True
```

The bare star makes target keyword-only. Using a truthy fallback would discard a caller-supplied empty list. Returning the result of append would return None.

## Today's challenge

Append x to history and return the same list, even when supplied empty. Isolate calls without history.

Complete this definition in [challenges/d11.py](../../challenges/d11.py).

```python
def record(x, *, history=None): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d11 import record

print(record("end", history=["start"]))
```

Expected output

```text
['start', 'end']
```

<details>
<summary>Show a hint</summary>

Decide whether to allocate before appending. Return the modified object.

</details>

```bash
python3 study.py 11
```

[Test cases](../../tests/d11.py) · [Reference solution](../../solutions/d11.py)



## Recall without looking

Is a tuple containing a list safe as a default?

<details>
<summary>Check your answer</summary>

The tuple keeps fixed references but its list can still change across calls.

</details>

**Go further.** Verify that two explicit histories grow independently.

[Python documentation](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)

---

[10 · Loops](../10_loops/README.md) · [Syllabus](../../README.md#syllabus) · [12 · Modules](../12_modules/README.md)
