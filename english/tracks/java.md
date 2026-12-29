[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Java to Python

## Streams and data models

Predict both outputs. You can follow this track running just the Python snippet.

**Java**

```java
var ids = java.util.List.of(3, -1, 5);
var doubles = ids.stream().filter(x -> x > 0).map(x -> 2 * x).toList();
System.out.println(doubles);
```

**Python**

```python
ids = [3, -1, 5]
doubles = [2 * x for x in ids if x > 0]
print(doubles)
```

<details>
<summary>Compare results</summary>

The Java 17 JShell fragment and Python both produce [6, 10]. The comprehension creates a mutable list. Stream.toList() returns an unmodifiable list.

</details>

## Two habits to revisit

- Java equals often maps to Python ==. A custom class inherits identity-based equality from object unless it implements value semantics.
- Try a module for static utilities, a frozen dataclass for a record and with for try-with-resources.

## Your first five lessons

1. [01 · Equality and identity](../days/01_introduction_to_python/README.md)
1. [12 · Modules and paths](../days/12_modules/README.md)
1. [13 · Comprehensions](../days/13_list_comprehensions/README.md)
1. [19 · Files and resources](../days/19_file_handling/README.md)
1. [21 · Data classes](../days/21_classes_and_objects/README.md)

**Transfer exercise.** Sum the doubled values using a generator without building a list. Test empty input.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
