# Contributing

[Course home](README.md)

Start with a reproducible difference. If a lesson is confusing, open an issue including the day, your language, what you expected and what happened. Leave out personal data and credentials.

## Add a track

1. Follow the [Go example](tracks/go.md). Include short comparable snippets in your language and Python.
2. Mention version-specific behavior. Explain two habits to revisit, link five lessons and propose a transfer exercise.
3. Link your track in the [language table](README.md#choose-your-language) and check the snippets.

## Improve a challenge

- Keep `challenges` unsolved. Put reference code in `solutions` and edge cases in `tests`.
- Support Python 3.11 and the standard library. Update the README when the test count changes.
- Run the commands below from `english/` before opening a pull request. Describe the issue and the behavior you verified.

```bash
python3 study.py --solutions
python3 cli.py data/orders.jsonl --solution
```
