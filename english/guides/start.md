[Home](../README.md) · [Diagnostic](diagnostic.md) · [Day 1](../days/01_introduction_to_python/README.md)

# Your first session

You need Python 3.11 or newer, a terminal and a text editor. All automated tests use the standard library. Day 25 includes an optional pandas example. If you only want to read, browse the lessons and expand answers on GitHub.

## Check your interpreter

Run `python3 --version` on Linux or macOS. On Windows use `py -3 --version` and replace `python3` with `py -3` throughout. Inside an active virtual environment you can use `python`.

Install from [python.org](https://www.python.org/downloads/) or your system package manager if needed. The UTC and TOML challenges use features introduced in Python 3.11.

## Get a copy

- **With Git**, copy the HTTPS URL from **Code**, then run `git clone` followed by a space and that URL.
- **Without Git**, choose **Code → Download ZIP** and extract it.

Open a terminal inside the repository's `english/` folder. Check that `ls` or `dir` shows `days`, `challenges` and `tests`.

```bash
python3 study.py 1 --solutions
```

Seeing `1/1 challenges passed` confirms that the reference works on your machine.

## Complete a challenge

1. Open [day 1](../days/01_introduction_to_python/README.md). Write down your prediction before revealing the output.
2. Keep the signature in [challenges/d01.py](../challenges/d01.py) and replace `raise NotImplementedError`. In class templates replace `pass` and add any required decorators.
3. Save and run `python3 study.py 1`.
4. Read the failed test name and the last traceback line. In `assertEqual(actual, expected)` your result is on the left. Try `python3 study.py 1 --hint` when stuck.
5. Explain your solution before opening the [reference](../solutions/d01.py). Several implementations can be correct.

For example, `AssertionError: 20 != 0` in `test_zero` on day 2 means you used the fallback for an explicit value. Compare `bool(0)` with `0 is None`.

## Resume your work

| Action | Command |
| --- | --- |
| Review progress | `python3 study.py --progress` |
| Run one challenge | `python3 study.py 8` |
| Get a hint | `python3 study.py 8 --hint` |
| Check one reference | `python3 study.py 8 --solutions` |
| Check all your work | `python3 study.py` |
| Verify all references | `python3 study.py --solutions` |
| Try the finished app | `python3 cli.py data/orders.jsonl --solution` |

Progress is recalculated from your files. Back them up before switching computers. Untouched templates stay pending. Full evaluation exits unsuccessfully while work remains. The progress summary tolerates pending items and flags failures.

## Pocket syntax guide

```python
def labels(names: list[str], *, prefix: str = "@") -> list[str]:
    result = []
    for name in names:
        if name:
            result.append(f"{prefix}{name.lower()}")
    return result


print(labels(["Ada", "", "Lin"], prefix="#"))
```

- A colon opens a block. Use four spaces per level. Align return with for to finish the entire loop first.
- The annotations document input and output types. The star makes prefix keyword-only.
- The condition drops the empty string. An f-string evaluates expressions inside braces. This prints `['#ada', '#lin']`.
- In the interactive interpreter, finish a definition with a blank line before trying a call.

## Virtual environments

Optional isolation requires no activation. Invoke the local executable directly.

**Linux and macOS**

```bash
python3 -m venv .venv
.venv/bin/python study.py 1 --solutions
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe study.py 1 --solutions
```

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Cannot open study.py | Enter the English folder. |
| IndentationError | Check blocks and avoid mixing spaces and tabs. |
| Missing tomllib | Check your terminal's Python version. |
| Still pending | Save the challenge and remove its placeholder. |
| Exercise 38 TimeoutError | Start all requests before waiting for individual results. |
| Passed without doing the exercise | Remove `--solutions`. |

[Choose your track](../README.md#choose-your-language) · [Start day 1](../days/01_introduction_to_python/README.md)
