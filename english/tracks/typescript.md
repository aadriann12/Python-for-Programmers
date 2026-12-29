[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From TypeScript to Python

## Annotations and external data

Predict both outputs. You can follow this track running just the Python snippet.

**TypeScript**

```typescript
type User = { name: string };
const greet = (u: User): string => u.name.toUpperCase();
console.log(greet({ name: "Ada" }));
```

**Python**

```python
from typing import TypedDict


class User(TypedDict):
    name: str


def greet(u: User) -> str:
    return u["name"].upper()


print(greet({"name": "Ada"}))
```

<details>
<summary>Compare results</summary>

Both print ADA. A TypedDict documents keys for static tools. The runtime object remains a dictionary and a missing name raises KeyError.

</details>

## Two habits to revisit

- An optional field corresponds to NotRequired[str]. A required nullable field accepts both strings and None. Separate key presence from value constraints.
- Type narrowing with typeof resembles isinstance. For JSON combine mapping patterns with guards and reject unexpected shapes explicitly.

## Your first five lessons

1. [08 · Dictionaries and absence](../days/08_dictionaries/README.md)
1. [15 · Runtime types](../days/15_python_type_errors/README.md)
1. [21 · Data classes](../days/21_classes_and_objects/README.md)
1. [35 · JSON and pattern matching](../days/35_json_and_pattern_matching/README.md)
1. [38 · Asynchronous concurrency](../days/38_asynchronous_concurrency/README.md)

**Transfer exercise.** Add an optional alias and a required nullable field. Test both forms of absence at runtime.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
