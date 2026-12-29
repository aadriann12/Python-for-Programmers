[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Ruby to Python

## Truth and list transformations

Predict both outputs. You can follow this track running just the Python snippet.

**Ruby**

```ruby
values = [0, "", [], nil, false, 2]
p values.select { |x| x }
```

**Python**

```python
values = [0, "", [], None, False, 2]
print([x for x in values if x])
```

<details>
<summary>Compare results</summary>

Ruby keeps zero, the empty string, the empty array and two. Python only keeps two. Define your filtering rule before translating a select block.

</details>

## Two habits to revisit

- To skip only nulls use an identity check against None. Comparing for inequality with False would discard zero too.
- Ruby yield invokes a supplied block. Python yield suspends a generator and offers a value to the caller. Pass a function explicitly for a callback.

## Your first five lessons

1. [02 · The disappearing zero](../days/02_variables_and_built_in_functions/README.md)
1. [13 · Comprehensions](../days/13_list_comprehensions/README.md)
1. [15 · Runtime types](../days/15_python_type_errors/README.md)
1. [31 · Generators](../days/31_generators/README.md)
1. [37 · Functions and decorators](../days/37_functions_and_decorators/README.md)

**Transfer exercise.** Translate compact while preserving zeros and empty lists. Then implement the same operation lazily.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
