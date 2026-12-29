[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From C# to Python

## LINQ and deferred execution

Predict both outputs. You can follow this track running just the Python snippet.

**C#**

```csharp
using System;
using System.Linq;
var xs = new[] {2, 4};
var query = xs.Select(n => n * 2);
Console.WriteLine(query.Sum());
Console.WriteLine(query.Sum());
```

**Python**

```python
xs = [2, 4]
query = (n * 2 for n in xs)
print(sum(query))
print(sum(query))
```

<details>
<summary>Compare results</summary>

Here LINQ traverses the array twice and returns 12 twice. Python prints 12 and then 0 because the first sum consumed the generator. Save a list for repeated traversal.

</details>

## Two habits to revisit

- Translate null coalescing with an explicit None check. For OrderBy followed by ThenBy give sorted a tuple key.
- Use with for objects supporting context management and @property for computed attributes.

## Your first five lessons

1. [14 · Stable sorting](../days/14_higher_order_functions/README.md)
1. [19 · Files and resources](../days/19_file_handling/README.md)
1. [31 · Generators](../days/31_generators/README.md)
1. [21 · Data classes](../days/21_classes_and_objects/README.md)
1. [38 · Asynchronous concurrency](../days/38_asynchronous_concurrency/README.md)

**Transfer exercise.** Repeat the sum without caching doubled values by defining a function that creates a fresh generator.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
