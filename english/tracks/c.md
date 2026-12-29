[Home](../README.md) · [All tracks](../README.md#choose-your-language) · [Setup](../guides/start.md)

# From C to Python

## Division, bounds and text

Predict both outputs. You can follow this track running just the Python snippet.

**C**

```c
#include <stdio.h>
int main(void) {
    printf("%d %d\n", -7 / 3, -7 % 3);
    return 0;
}
```

**Python**

```python
print(-7 // 3, -7 % 3)
```

<details>
<summary>Compare results</summary>

Modern C prints −2 −1. Python prints −3 2. In both languages multiplying the quotient by the divisor and adding the remainder reconstructs the dividend. Rounding changes the remainder's sign.

</details>

## Two habits to revisit

- For UTF-8 strings strlen counts bytes up to the first null byte. Python len on str counts code points. Encode before measuring a byte limit.
- Negative list indices count from the end. Invalid indices raise IndexError while slices clamp to bounds. Validate external positions first.

## Your first five lessons

1. [03 · Division and remainder](../days/03_operators/README.md)
1. [04 · Text and slicing](../days/04_strings/README.md)
1. [09 · Chained comparisons](../days/09_conditionals/README.md)
1. [17 · Precise exception handling](../days/17_exception_handling/README.md)
1. [19 · Files and resources](../days/19_file_handling/README.md)

**Transfer exercise.** Compare UTF-8 byte length with code-point length for accented text and emoji.

[Full syllabus](../README.md#syllabus) · [Workshops](../guides/review.md)
