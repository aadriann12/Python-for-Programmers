[19 · File handling](../19_file_handling/README.md) · [Syllabus](../../README.md#syllabus) · [21 · Classes and objects](../21_classes_and_objects/README.md)

# 20 · Python package manager

**pip, dependencies and pyproject.toml**

Run `python3 -m pip --version` to identify the installer and `python3 -m pip list` to inspect packages. A project declares its name and dependencies in the project table of pyproject.toml. Try `python3 -m pip show pandas` before installing anything. Day 23 covers isolation.

## Practice · Environments and packages

**Which interpreter actually runs your project?**

A virtual environment has its own interpreter entry point and packages. Activation changes terminal command lookup. You can also invoke its executable directly. Check sys.executable if your editor and terminal disagree about available packages.

## Inspect installed packages

This reads metadata from your current environment. The list depends on which packages you have installed.

```python
from importlib.metadata import distributions

packages = sorted(
    dist.metadata["Name"] for dist in distributions() if dist.metadata["Name"]
)
print(packages[:5])
```

## Worked example

```python
import tomllib

text = '[project]\nname = "planner"\nrequires-python = ">=3.11"'
config = tomllib.loads(text)
print(config["project"])
print(config["project"]["requires-python"])
```

Output

```text
{'name': 'planner', 'requires-python': '>=3.11'}
>=3.11
```

The TOML table becomes a nested dictionary. Use tomllib.loads for text and tomllib.load for binary file handles. Reading metadata does not install dependencies.

## Today's challenge

Use tomllib to read project.name from TOML text. Propagate KeyError if missing.

Complete this definition in [challenges/d20.py](../../challenges/d20.py).

```python
def project_name(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d20 import project_name

print(project_name('[project]\nname = "planner"'))
```

Expected output

```text
planner
```

<details>
<summary>Show a hint</summary>

Index both required keys directly after parsing.

</details>

```bash
python3 study.py 20
```

[Test cases](../../tests/d20.py) · [Reference solution](../../solutions/d20.py)

[Virtual environment instructions](../../guides/start.md#virtual-environments)

## Recall without looking

Why use python -m pip?

<details>
<summary>Check your answer</summary>

The selected interpreter loads its own pip module, making the target environment explicit.

</details>

**Go further.** Create an environment with python3 -m venv .venv and compare sys.executable inside and outside it.

[Python documentation](https://docs.python.org/3/library/tomllib.html)


[Workshop 2](../../guides/review.md#workshop-2)

---

[19 · File handling](../19_file_handling/README.md) · [Syllabus](../../README.md#syllabus) · [21 · Classes and objects](../21_classes_and_objects/README.md)
