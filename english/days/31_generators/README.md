[Syllabus](../../README.md#syllabus) · [32 · Objects and protocols](../32_objects_and_protocols/README.md)

# 31 · Generators

**How do you handle a stream of unknown size?**

Calling a function containing yield creates a generator. Each request resumes execution where it paused. Consumers can request just enough work. A filter that rejects every element of an infinite source may never produce its first result.

## Predict the output

As in PHP or JavaScript generators, identify the call consuming the first item and the one exhausting the rest.

```python
g = (x * x for x in range(3))
print(next(g), list(g), list(g))
```

<details>
<summary>Check your prediction</summary>

```text
0 [1, 4] []
```

</details>

## Worked example

```python
from itertools import count, islice


def evens():
    for n in count():
        if n % 2 == 0:
            yield n


stream = evens()
print(list(islice(stream, 3)))
print(next(stream))
```

Output

```text
[0, 2, 4]
6
```

The count iterator runs forever. The islice call requests three results and leaves the stream ready to continue. Converting that whole stream to a list would never finish. Memory depends on the state retained between pauses.

## Today's challenge

Yield only values greater than zero on demand. The input may be infinite.

Complete this definition in [challenges/d31.py](../../challenges/d31.py).

```python
def positives(numbers): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d31 import positives

print(list(positives([-3, 0, 5, 2])))
```

Expected output

```text
[5, 2]
```

<details>
<summary>Show a hint</summary>

Iterate directly and yield a number as soon as it passes.

</details>

```bash
python3 study.py 31
```

[Test cases](../../tests/d31.py) · [Reference solution](../../solutions/d31.py)



## Recall without looking

When does a conversion error after the first yield surface?

<details>
<summary>Check your answer</summary>

On a later request that reaches the conversion. Creating the generator does not execute its body.

</details>

**Go further.** Chain a filter, transformation and five-item limit with generators.

[Python documentation](https://docs.python.org/3/tutorial/classes.html#generators)

---

[Syllabus](../../README.md#syllabus) · [32 · Objects and protocols](../32_objects_and_protocols/README.md)
