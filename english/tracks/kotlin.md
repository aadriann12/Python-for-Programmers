[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Kotlin to Python

## Nullability and defaults

Predict both outputs. You can follow this track running just the Python snippet.

**Kotlin**

```kotlin
fun main() {
    val limit: Int? = 0
    println(limit ?: 20)
}
```

**Python**

```python
limit = 0
print(20 if limit is None else limit)
```

<details>
<summary>Compare results</summary>

Zero survives in both versions. Elvis falls back on null. Python or would also replace a legitimate zero.

</details>

## Two habits to revisit

- A val reference can point to a mutable collection. In Python assigning another name shares the list and the name itself can be rebound.
- For a data class try @dataclass and use dataclasses.replace to update a copy. Frozen fields can still contain mutable objects.

## Your first five lessons

1. [02 · The disappearing zero](../days/02_variables_and_built_in_functions/README.md)
1. [05 · Shared lists](../days/05_lists/README.md)
1. [11 · Mutable defaults](../days/11_functions/README.md)
1. [15 · Runtime types](../days/15_python_type_errors/README.md)
1. [21 · Data classes](../days/21_classes_and_objects/README.md)

**Transfer exercise.** Model a product with name and price. Change the price on a copy and verify the first product stays unchanged.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
