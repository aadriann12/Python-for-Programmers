[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From PHP to Python

## Arrays, keys and nulls

Predict both outputs. You can follow this track running just the Python snippet.

**PHP**

```php
$p = ["lang" => null];
var_dump(isset($p["lang"]), array_key_exists("lang", $p));
```

**Python**

```python
p = {"lang": None}
print(p.get("lang") is not None, "lang" in p)
```

<details>
<summary>Compare results</summary>

Both show false followed by true. A key may exist with a null value. To mimic PHP null coalescing, store the result of get and replace it only if it is None.

</details>

## Two habits to revisit

- Translate arrays according to their purpose. Use lists for sequences, dictionaries for mappings and sets for unique items. Assigning lists shares references.
- The string "0" is falsy in PHP and truthy in Python. Python equality does not convert it to an integer.

## Your first five lessons

1. [02 · The disappearing zero](../days/02_variables_and_built_in_functions/README.md)
1. [05 · Shared lists](../days/05_lists/README.md)
1. [08 · Dictionaries and absence](../days/08_dictionaries/README.md)
1. [31 · Generators](../days/31_generators/README.md)
1. [36 · SQLite parameters](../days/36_sqlite_parameters/README.md)

**Transfer exercise.** Port a parameterized PDO query to SQLite. Try a surname containing a quote.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
