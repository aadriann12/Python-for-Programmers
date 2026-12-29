[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Swift to Python

## Value semantics and optionals

Predict both outputs. You can follow this track running just the Python snippet.

**Swift**

```swift
var a = [1, 2]
var b = a
b.append(3)
print(a.count, b.count)
```

**Python**

```python
a = [1, 2]
b = a
b.append(3)
print(len(a), len(b))
```

<details>
<summary>Compare results</summary>

Swift arrays have value semantics and print 2 3. Python shares one list and prints 3 3. Use list(a) for an independent outer container.

</details>

## Two habits to revisit

- Replace None explicitly to preserve null coalescing behavior. Python annotations do not require unwrapping before method calls.
- Translate compactMap with a conversion generator and a comprehension filtering out None. Preserve zero and run each conversion once.

## Your first five lessons

1. [01 · Equality and identity](../days/01_introduction_to_python/README.md)
1. [02 · The disappearing zero](../days/02_variables_and_built_in_functions/README.md)
1. [05 · Shared lists](../days/05_lists/README.md)
1. [13 · Comprehensions](../days/13_list_comprehensions/README.md)
1. [17 · Precise exception handling](../days/17_exception_handling/README.md)

**Transfer exercise.** Convert strings to integers while dropping failed conversions. Include zero and an empty string.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
