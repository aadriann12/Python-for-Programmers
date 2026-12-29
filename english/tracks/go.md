[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From Go to Python

## Map presence and errors

Predict both outputs. You can follow this track running just the Python snippet.

**Go**

```go
package main
import "fmt"
func main() {
    m := map[string]int{"x": 0}
    value, ok := m["y"]
    fmt.Println(value, ok)
}
```

**Python**

```python
m = {"x": 0}
print(m.get("y", 0), "y" in m)
```

<details>
<summary>Compare results</summary>

Both show zero and false. Direct Python indexing would raise KeyError for the absent key. Distinguish a missing key from an explicit zero with membership or a sentinel.

</details>

## Two habits to revisit

- Return multiple values with tuple packing and unpacking. Let conversion errors reach a layer capable of handling ValueError.
- Asyncio needs cooperative suspension points. CPU-intensive work in a coroutine can block the loop even if you previously ran it in a goroutine.

## Your first five lessons

1. [06 · Unpacking](../days/06_tuples/README.md)
1. [08 · Dictionaries and absence](../days/08_dictionaries/README.md)
1. [17 · Precise exception handling](../days/17_exception_handling/README.md)
1. [32 · Objects and protocols](../days/32_objects_and_protocols/README.md)
1. [38 · Asynchronous concurrency](../days/38_asynchronous_concurrency/README.md)

**Transfer exercise.** Write a lookup returning value and presence. Test zero, absence and None.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
