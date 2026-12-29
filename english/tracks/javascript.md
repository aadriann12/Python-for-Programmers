[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From JavaScript to Python

## Missing values and asynchronous calls

Predict both outputs. You can follow this track running just the Python snippet.

**JavaScript**

```javascript
const attempts = 0;
console.log(attempts ?? 3, attempts || 3);
```

**Python**

```python
attempts = 0
print(3 if attempts is None else attempts, attempts or 3)
```

<details>
<summary>Compare results</summary>

Both examples print 0 3. To translate nullish coalescing, check explicitly for None. In a dictionary decide whether an absent key and an explicit null have different meanings.

</details>

## Two habits to revisit

- An empty JS array is truthy. In Python testing the list directly checks whether it has elements.
- Calling an async JavaScript function starts its body immediately. Python returns a coroutine to await or schedule. For a simple Promise.all use await asyncio.gather(*tasks).

## Your first five lessons

1. [02 · The disappearing zero](../days/02_variables_and_built_in_functions/README.md)
1. [08 · Dictionaries and absence](../days/08_dictionaries/README.md)
1. [11 · Mutable defaults](../days/11_functions/README.md)
1. [13 · Comprehensions](../days/13_list_comprehensions/README.md)
1. [38 · Asynchronous concurrency](../days/38_asynchronous_concurrency/README.md)

**Transfer exercise.** Translate a filter, map and find chain using next on a generator. Choose a fallback for no matches.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
