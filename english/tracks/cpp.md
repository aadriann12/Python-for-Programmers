[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From C++ to Python

## Copies and references

Predict both outputs. You can follow this track running just the Python snippet.

**C++**

```cpp
#include <iostream>
#include <vector>
int main() {
    std::vector<int> a{1};
    auto b = a;
    b.push_back(2);
    std::cout << a.size();
}
```

**Python**

```python
a = [1]
b = a
b.append(2)
print(len(a))
```

<details>
<summary>Compare results</summary>

The original C++ vector retains size 1. Python's list grows to 2. Use a.copy() for a shallow copy and decide which nested mutable elements should remain shared.

</details>

## Two habits to revisit

- Use with for deterministic resource cleanup similar to RAII. Avoid relying on the timing of __del__ to close files.
- Port generic range algorithms using iterables. For one pass, skip indexing and length queries so generators also work.

## Your first five lessons

1. [01 · Equality and identity](../days/01.md)
1. [05 · Shared lists](../days/05.md)
1. [19 · Files and resources](../days/19.md)
1. [20 · Generators](../days/20.md)
1. [22 · Objects and protocols](../days/22.md)

**Transfer exercise.** Compare copy.copy and copy.deepcopy after changing an inner list.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
