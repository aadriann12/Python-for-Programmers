[Home](../README.md) · [Setup](start.md)

# Where should I start?

Predict all five outputs without running the code. Give a reason for each result. If you guessed correctly, try the linked exercise before moving on.

## A · References

```python
a = [[0]]
b = a.copy()
b[0].append(1)
print(a, a is b)
```

<details>
<summary>Answer and lessons</summary>

`[[0, 1]] False`. Only the outer container was copied. Review [identity](../days/01.md) and [shared lists](../days/05.md).

</details>

## B · Missing values

```python
data = {"level": None}
print(data.get("level", 3), data.get("level") or 3, bool("0"))
```

<details>
<summary>Answer and lessons</summary>

`None 3 True`. The key exists, its value is falsy and the string contains one character. Review [truthiness](../days/02.md) and [dictionaries](../days/08.md).

</details>

## C · Calls

```python
def add(x, queue=[]):
    queue.append(x)
    return len(queue)


print(add("A"), add("B", []), add("C"))
```

<details>
<summary>Answer and lessons</summary>

`1 1 2`. The first and third calls share a default list. Review [mutable defaults](../days/11.md) and [decorators](../days/28.md).

</details>

## D · Consumption

```python
xs = (x for x in range(4))
print(next(xs), sum(xs), list(xs))
```

<details>
<summary>Answer and lessons</summary>

`0 6 []`. The sum exhausts the remaining items. Review [iteration](../days/10.md), [generators](../days/20.md) and [protocols](../days/22.md).

</details>

## E · Validation

```python
import json

value = json.loads("true")
print(isinstance(value, int), type(value) is int, value == 1)
```

<details>
<summary>Answer and lessons</summary>

`True False True`. Python booleans subclass integers. Review [types](../days/15.md), [JSON](../days/26.md) and [order validation](../days/30.md).

</details>

## Decide what to study

- Unsure about A or B? Start at [day 1](../days/01.md).
- Trouble with C or D? Begin with [functions](../days/11.md) and complete [workshop 2](review.md#workshop-2).
- Only E surprised you? Review [types](../days/15.md) before [modeling](../days/21.md).
- Explained all five? Try the [final project](../days/30.md) without the reference. Return to the [syllabus](../README.md#syllabus) for topics this diagnostic skips.
