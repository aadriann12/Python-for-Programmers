[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Rust to Python

## Ownership and iterators

Predict both outputs. You can follow this track running just the Python snippet.

**Rust**

```rust
fn main() {
    let xs = vec![2, 3];
    let doubles: Vec<_> = xs.iter().map(|x| *x * 2).collect();
    println!("{:?} {:?}", xs, doubles);
}
```

**Python**

```python
xs = [2, 3]
doubles = [x * 2 for x in xs]
print(xs, doubles)
```

<details>
<summary>Compare results</summary>

Both preserve the input and produce [4, 6]. Rust borrows the elements here. Python has no borrow checker and multiple references can modify the same collection.

</details>

## Two habits to revisit

- Use None for a missing optional value unless it already has a distinct meaning. Python match does not require exhaustive cases.
- Many Rust terminal operations consume an iterator by value. An exhausted Python generator remains accessible but yields nothing further.

## Your first five lessons

1. [05 · Shared lists](../days/05_lists/README.md)
1. [08 · Dictionaries and absence](../days/08_dictionaries/README.md)
1. [31 · Generators](../days/31_generators/README.md)
1. [32 · Objects and protocols](../days/32_objects_and_protocols/README.md)
1. [35 · JSON and pattern matching](../days/35_json_and_pattern_matching/README.md)

**Transfer exercise.** Run a consumer twice on a list and then twice on the same iterator. Compare results.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
