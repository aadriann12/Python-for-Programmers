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

`[[0, 1]] False`. Only the outer container was copied. Review [identity](../days/01_introduction_to_python/README.md) and [shared lists](../days/05_lists/README.md).

</details>

## B · Missing values

```python
data = {"level": None}
print(data.get("level", 3), data.get("level") or 3, bool("0"))
```

<details>
<summary>Answer and lessons</summary>

`None 3 True`. The key exists, its value is falsy and the string contains one character. Review [truthiness](../days/02_variables_and_built_in_functions/README.md) and [dictionaries](../days/08_dictionaries/README.md).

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

`1 1 2`. The first and third calls share a default list. Review [mutable defaults](../days/11_functions/README.md) and [decorators](../days/37_functions_and_decorators/README.md).

</details>

## D · Consumption

```python
xs = (x for x in range(4))
print(next(xs), sum(xs), list(xs))
```

<details>
<summary>Answer and lessons</summary>

`0 6 []`. The sum exhausts the remaining items. Review [iteration](../days/10_loops/README.md), [generators](../days/31_generators/README.md) and [protocols](../days/32_objects_and_protocols/README.md).

</details>

## E · Validation

```python
import json

value = json.loads("true")
print(isinstance(value, int), type(value) is int, value == 1)
```

<details>
<summary>Answer and lessons</summary>

`True False True`. Python booleans subclass integers. Review [types](../days/15_python_type_errors/README.md), [JSON](../days/35_json_and_pattern_matching/README.md) and [order validation](../days/30_conclusions_and_final_project/README.md).

</details>

## Decide what to study

- Unsure about A or B? Start at [day 1](../days/01_introduction_to_python/README.md).
- Trouble with C or D? Begin with [functions](../days/11_functions/README.md) and complete [workshop 2](review.md#workshop-2).
- Only E surprised you? Review [types](../days/15_python_type_errors/README.md) before [modeling](../days/21_classes_and_objects/README.md).
- Explained all five? Try the [final project](../days/30_conclusions_and_final_project/README.md) without the reference. Return to the [syllabus](../README.md#syllabus) for topics this diagnostic skips.
