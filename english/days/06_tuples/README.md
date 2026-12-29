[05 · Lists](../05_lists/README.md) · [Syllabus](../../README.md#syllabus) · [07 · Sets](../07_sets/README.md)

# 06 · Tuples

**Immutability, packing and unpacking**

The pair `p = (3, 5)` fixes two positions. Read `p[0]` or unpack with `x, y = p`. A tuple can be a key when every element is hashable. A nested list remains mutable.

## Practice · Unpacking

**How do you separate variable-length fields?**

A log entry might start with a time, end with a status code and have any number of words between them. Reserve names for the endpoints and capture the rest with a star. Each nesting level permits one starred target.

## Predict the output

Compare this with JavaScript destructuring. What type will the middle section have?

```python
a, *middle, b = range(5)
print(a, middle, b)
```

<details>
<summary>Check your prediction</summary>

```text
0 [1, 2, 3] 4
```

</details>

## Worked example

```python
for line in ("10:05 signup user 201", "10:06 204"):
    hour, *message, status = line.split()
    print(hour, message, status)
```

Output

```text
10:05 ['signup', 'user'] 201
10:06 [] 204
```

The second message is an empty list. A single field would raise ValueError because two positions are mandatory. The starred capture consumes the iterable and stores the remaining items in memory.

## Today's challenge

Split a nonempty sequence into a pair containing a list of directories and the final filename.

Complete this definition in [challenges/d06.py](../../challenges/d06.py).

```python
def path_parts(parts): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d06 import path_parts

print(path_parts(["src", "app", "main.py"]))
```

Expected output

```text
(['src', 'app'], 'main.py')
```

<details>
<summary>Show a hint</summary>

Place the starred capture before the required final name.

</details>

```bash
python3 study.py 6
```

[Test cases](../../tests/d06.py) · [Reference solution](../../solutions/d06.py)



## Recall without looking

Does (42) make a tuple?

<details>
<summary>Check your answer</summary>

It is still an integer. Write (42,) for a one-item tuple. This matters when binding SQL parameters.

</details>

**Go further.** Extract the first and last hops of a network route. Decide how to handle a single hop.

[Python documentation](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)

---

[05 · Lists](../05_lists/README.md) · [Syllabus](../../README.md#syllabus) · [07 · Sets](../07_sets/README.md)
