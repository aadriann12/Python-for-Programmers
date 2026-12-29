[36 · SQLite parameters](../36_sqlite_parameters/README.md) · [Syllabus](../../README.md#syllabus) · [38 · Asynchronous concurrency](../38_asynchronous_concurrency/README.md)

# 37 · Functions and decorators

**How do you add behavior across functions?**

A function can accept another and return a third that remembers the original via a closure. Decorator syntax rebinds the function name to the decorated result at definition time.

## Predict the output

Like wrapping a JavaScript callback, decide whether the text or its length gets doubled.

```python
def double(fn):
    return lambda x: 2 * fn(x)


print(double(len)("abc"))
```

<details>
<summary>Check your prediction</summary>

```text
6
```

</details>

## Worked example

```python
from functools import wraps


def trace(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("Calling", fn.__name__)
        return fn(*args, **kwargs)

    return wrapper


@trace
def add(a, b=1):
    return a + b


print(add(2, b=5), add.__name__)
```

Output

```text
Calling add
7 add
```

The outer function returns the wrapper without calling it. Positional and keyword arguments are collected then expanded into the original function. The wraps decorator preserves metadata such as name and documentation.

## Today's challenge

Write a decorator that returns None for ValueError and propagates other failures. Preserve metadata and support keyword arguments.

Complete this definition in [challenges/d37.py](../../challenges/d37.py).

```python
def safe(fn): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d37 import safe

print(safe(int)("text"))
```

Expected output

```text
None
```

<details>
<summary>Show a hint</summary>

Put try around the inner invocation. The outer function must return a callable.

</details>

```bash
python3 study.py 37
```

[Test cases](../../tests/d37.py) · [Reference solution](../../solutions/d37.py)



## Recall without looking

Why avoid returning the result of calling the wrapper during decoration?

<details>
<summary>Check your answer</summary>

It would execute prematurely, likely without required arguments, and replace the function with its result.

</details>

**Go further.** Add an independent call counter per decorated function using nonlocal.

[Python documentation](https://docs.python.org/3/library/functools.html#functools.wraps)

---

[36 · SQLite parameters](../36_sqlite_parameters/README.md) · [Syllabus](../../README.md#syllabus) · [38 · Asynchronous concurrency](../38_asynchronous_concurrency/README.md)
