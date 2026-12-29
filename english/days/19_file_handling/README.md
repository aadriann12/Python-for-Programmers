[18 · Regular expressions](../18_regular_expressions/README.md) · [Syllabus](../../README.md#syllabus) · [20 · Python package manager](../20_python_package_manager/README.md)

# 19 · File handling

**Opening, reading, writing and closing**

Mode `r` reads, `a` appends and `w` replaces existing content. Specify the encoding for text. A `with` block closes the file on exit.

## Practice · Files and resources

**How do you read large files and close them reliably?**

A text file yields lines, usually including their trailing newline. A with block calls the context manager's exit method even when leaving through a return or exception. Practice using a file in memory first.

## Predict the output

Compare with C# using and Java try-with-resources. What does line iteration preserve?

```python
from io import StringIO

print(list(StringIO("one\ntwo")))
```

<details>
<summary>Check your prediction</summary>

```text
['one\n', 'two']
```

</details>

## Worked example

```python
from io import StringIO

with StringIO("hello\n  \nend") as stream:
    for i, line in enumerate(stream, 1):
        print(i, repr(line), bool(line.strip()))
print(stream.closed)
```

Output

```text
1 'hello\n' True
2 '  \n' False
3 'end' True
True
```

The strip method removes whitespace at both ends. A whitespace-only line becomes empty. Specify UTF-8 for disk files and avoid readlines when counting and discarding lines.

## Today's challenge

Count lines containing at least one non-whitespace character. Read UTF-8 and propagate FileNotFoundError.

Complete this definition in [challenges/d19.py](../../challenges/d19.py).

```python
def count_lines(path_parts): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d19 import count_lines

print(count_lines("data/notes.txt"))
```

Expected output

```text
2
```

<details>
<summary>Show a hint</summary>

Add one for each line that survives filtering. The last line might lack a newline.

</details>

```bash
python3 study.py 19
```

[Test cases](../../tests/d19.py) · [Reference solution](../../solutions/d19.py)



## Recall without looking

Why would testing the raw line count blank lines?

<details>
<summary>Check your answer</summary>

A newline is a character and a one-character string is truthy.

</details>

**Go further.** Also return the first nonblank line number in a single pass.

[Python documentation](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)

---

[18 · Regular expressions](../18_regular_expressions/README.md) · [Syllabus](../../README.md#syllabus) · [20 · Python package manager](../20_python_package_manager/README.md)
