[13 · List comprehensions](../13_list_comprehensions/README.md) · [Syllabus](../../README.md#syllabus) · [15 · Python type errors](../15_python_type_errors/README.md)

# 14 · Higher-order functions

**Callbacks, lambda, map, filter and sorted**

A higher-order function takes or returns functions. `list(map(str, [1, 2]))` converts each integer. `filter` keeps items passing a predicate and `sorted` accepts a key function.

## Practice · Stable sorting

**How do you mix ascending and descending order?**

A key function can return a tuple. Python compares fields from left to right until one differs. Equal keys retain input order. Negate just the numeric priority to place larger values first.

## Predict the output

Compare Ruby sort_by. Which equal-length string comes first?

```python
print(sorted(["zz", "a", "b"], key=len))
```

<details>
<summary>Check your prediction</summary>

```text
['a', 'b', 'zz']
```

</details>

## Worked example

```python
tasks = [("web", 2), ("api", 2), ("db", 4)]


def key(task):
    name, priority = task
    return -priority, name


print([key(t) for t in tasks])
print(sorted(tasks, key=key))
print(tasks)
```

Output

```text
[(-2, 'web'), (-2, 'api'), (-4, 'db')]
[('db', 4), ('api', 2), ('web', 2)]
[('web', 2), ('api', 2), ('db', 4)]
```

The keys reveal why −4 precedes −2. Names break priority ties alphabetically. Reversing the entire ordering would reverse the names too. The original list remains intact.

## Today's challenge

Sort (name, points) pairs by descending points then ascending name without changing the input.

Complete this definition in [challenges/d14.py](../../challenges/d14.py).

```python
def ranking(pairs): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d14 import ranking

print(ranking([("Sol", 8), ("Eva", 8), ("Ada", 9)]))
```

Expected output

```text
[('Ada', 9), ('Eva', 8), ('Sol', 8)]
```

<details>
<summary>Show a hint</summary>

Pass a function to key without calling it. A short lambda also works.

</details>

```bash
python3 study.py 14
```

[Test cases](../../tests/d14.py) · [Reference solution](../../solutions/d14.py)



## Recall without looking

When can you observe stability?

<details>
<summary>Check your answer</summary>

When records with equal keys have different values in another field, you can track their original order.

</details>

**Go further.** Use casefold for case-insensitive ordering and test equal normalized names.

[Python documentation](https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts)


**Optional practice** · [37 · Functions and decorators](../37_functions_and_decorators/README.md)

---

[13 · List comprehensions](../13_list_comprehensions/README.md) · [Syllabus](../../README.md#syllabus) · [15 · Python type errors](../15_python_type_errors/README.md)
