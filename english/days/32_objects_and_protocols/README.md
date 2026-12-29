[31 · Generators](../31_generators/README.md) · [Syllabus](../../README.md#syllabus) · [33 · Counting events](../33_counting_events/README.md)

# 32 · Objects and protocols

**What makes an object work in a loop?**

A protocol describes supported operations. Calling iter can invoke an object's __iter__ method. The result must be an iterator supporting next. Return a new iterator for each independent traversal.

## Predict the output

Java would use Iterable. Here iter requests a cursor and list consumes its values.

```python
print(list(iter(range(3))))
```

<details>
<summary>Check your prediction</summary>

```text
[0, 1, 2]
```

</details>

## Worked example

```python
class Colors:
    def __init__(self, values):
        self.values = tuple(values)

    def __iter__(self):
        return iter(self.values)


palette = Colors(iter(["red", "blue"]))
a, b = iter(palette), iter(palette)
print(next(a), next(a), next(b))
```

Output

```text
red blue red
```

Each cursor advances independently. A tuple makes a single-use source replayable at a memory cost proportional to its size. This requires a finite input.

## Today's challenge

Build Batch(data) with a tuple snapshot. Support two passes even if data is an iterator.

Complete this definition in [challenges/d32.py](../../challenges/d32.py).

```python
class Batch: ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d32 import Batch

print(list(Batch(iter([1, 2]))))
```

Expected output

```text
[1, 2]
```

<details>
<summary>Show a hint</summary>

Materialize once in the initializer. Create each iterator from stored values.

</details>

```bash
python3 study.py 32
```

[Test cases](../../tests/d32.py) · [Reference solution](../../solutions/d32.py)



## Recall without looking

What if you always return one saved iterator?

<details>
<summary>Check your answer</summary>

A second traversal continues where the first stopped and produces nothing if already exhausted.

</details>

**Go further.** Implement __len__ and observe the truth value of an empty batch.

[Python documentation](https://docs.python.org/3/tutorial/classes.html#iterators)

---

[31 · Generators](../31_generators/README.md) · [Syllabus](../../README.md#syllabus) · [33 · Counting events](../33_counting_events/README.md)
