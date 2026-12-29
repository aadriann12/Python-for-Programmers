[Syllabus](../../README.md#syllabus) · [02 · Variables and built-in functions](../02_variables_and_built_in_functions/README.md)

# 01 · Introduction to Python

**Interpreter, scripts, names and identity**

Run `python3 --version` and open `python3` to try expressions. In a .py file indentation groups statements and `print` displays results. Try `a = b = []` and inspect what the names share. [Set up your interpreter](../../guides/start.md).

## Practice · Equality and identity

**Why did my copy change?**

Assigning another name to a shopping basket gives both names access to the same list. Appending through one changes what both see. Rebinding a name to an empty list leaves the old basket alone. The same distinction explains which changes survive a function call.

## Predict the output

Java uses == for reference equality on objects. JavaScript arrays compare by identity with ===. Python lists compare element by element with == and by identity with is.

```python
a = [1]
b = [1]
print(a == b, a is b)
```

<details>
<summary>Check your prediction</summary>

```text
True False
```

</details>

## Worked example

```python
basket = ["bread"]
other = basket
duplicate = basket.copy()
other.append("tea")
print(basket, duplicate)
print(other is basket, duplicate is basket)
```

Output

```text
['bread', 'tea'] ['bread']
True False
```

A shallow copy creates a new outer list. Any nested lists would remain shared. Avoid testing strings or integers with is because the interpreter may reuse objects.

## Today's challenge

Return a pair of booleans indicating equality and identity, in that order.

Complete this definition in [challenges/d01.py](../../challenges/d01.py).

```python
def compare(a, b): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d01 import compare

print(compare([1], [1]))
```

Expected output

```text
(True, False)
```

<details>
<summary>Show a hint</summary>

A comma between two return expressions creates a tuple.

</details>

```bash
python3 study.py 1
```

[Test cases](../../tests/d01.py) · [Reference solution](../../solutions/d01.py)



## Recall without looking

Can equal lists have different identities?

<details>
<summary>Check your answer</summary>

Yes. Two freshly built lists with identical contents compare equal but occupy distinct containers.

</details>

**Go further.** Copy a nested shopping list, append tea inside the first row and explain which level needs copying.

[Python documentation](https://docs.python.org/3/reference/expressions.html#is-not)

---

[Syllabus](../../README.md#syllabus) · [02 · Variables and built-in functions](../02_variables_and_built_in_functions/README.md)
