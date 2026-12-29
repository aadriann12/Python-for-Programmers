[11 · Functions](../11_functions/README.md) · [Syllabus](../../README.md#syllabus) · [13 · List comprehensions](../13_list_comprehensions/README.md)

# 12 · Modules

**Imports, standard library and paths**

One file can group reusable functions. `import math` keeps the namespace for `math.sqrt(9)`. `from math import sqrt` lets you call `sqrt(9)` directly. Avoid shadowing existing modules with filenames.

## Practice · Modules and paths

**How do you separate reusable code from startup?**

A Python file can expose functions directly. Importing executes top-level code on first load, so opening files or launching a CLI there can surprise callers. A main guard limits the demonstration to direct execution.

## Predict the output

Compare the slash operator on Path objects with Path.Combine in C#.

```python
from pathlib import Path

print((Path("src") / "app.py").stem)
```

<details>
<summary>Check your prediction</summary>

```text
app
```

</details>

## Worked example

```python
from pathlib import Path


def describe(name):
    path_parts = Path(name)
    return path_parts.name, path_parts.stem, path_parts.suffixes


if __name__ == "__main__":
    print(describe("backups/may.tar.gz"))
```

Output

```text
('may.tar.gz', 'may.tar', ['.tar', '.gz'])
```

Path follows the host operating system. These properties work without a real file. The name includes extensions, stem removes the last one and suffixes lists them. PureWindowsPath can interpret Windows paths on other systems.

## Today's challenge

Return the filename without directories or its final extension. Import Path.

Complete this definition in [challenges/d12.py](../../challenges/d12.py).

```python
def stem(path_parts): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d12 import stem

print(stem("data/sales.tar.gz"))
```

Expected output

```text
sales.tar
```

<details>
<summary>Show a hint</summary>

Choose one of the three properties. No file access is needed.

</details>

```bash
python3 study.py 12
```

[Test cases](../../tests/d12.py) · [Reference solution](../../solutions/d12.py)



## Recall without looking

Why is splitting at the first dot fragile?

<details>
<summary>Check your answer</summary>

It can cut through a directory name, lose intermediate extensions or erase a hidden filename.

</details>

**Go further.** Save the example as a module. Compare importing it with running it directly.

[Python documentation](https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.stem)

---

[11 · Functions](../11_functions/README.md) · [Syllabus](../../README.md#syllabus) · [13 · List comprehensions](../13_list_comprehensions/README.md)
