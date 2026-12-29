[22 · Web scraping](../22_web_scraping/README.md) · [Syllabus](../../README.md#syllabus) · [24 · Statistics](../24_statistics/README.md)

# 23 · Virtual environments

**venv, activation and interpreters**

Run `python3 -m venv .venv`. Use `source .venv/bin/activate` on macOS or Linux and `.venv\Scripts\Activate.ps1` in PowerShell. Run `python -m pip --version` and exit with `deactivate`. You can also invoke the environment executable directly.

## Predict the output

```python
import sys

print(sys.prefix)
print(sys.base_prefix)
print(sys.prefix != sys.base_prefix)
```

<details>
<summary>Check your prediction</summary>

```text
Two paths and True inside a venv or False outside.
```

</details>

## Daily challenge

Detect a venv from the two sys prefixes.

[challenges/d23.py](../../challenges/d23.py)

```python
def in_venv(prefix, base_prefix): ...
```

<details>
<summary>Show a hint</summary>

Compare the active location with the base installation.

</details>

```bash
python3 study.py 23
```

[Tests](../../tests/d23.py) · [Solution](../../solutions/d23.py)

## Review

Must you activate the environment to use it?

<details>
<summary>Answer</summary>

You can invoke its Python directly. Activation changes the shell PATH.

</details>

---

[22 · Web scraping](../22_web_scraping/README.md) · [Syllabus](../../README.md#syllabus) · [24 · Statistics](../24_statistics/README.md)
