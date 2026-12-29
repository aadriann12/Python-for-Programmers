[25 · Pandas](../25_pandas/README.md) · [Syllabus](../../README.md#syllabus) · [27 · Python with MongoDB](../27_python_with_mongodb/README.md)

# 26 · Python web development

**HTTP, routes and HTML**

A server receives a method and path and returns status, headers and body. Escape user values before inserting them into HTML text. Separate page rendering from serving.

## Predict the output

```python
from html import escape

print(f"<p>{escape('A & B')}</p>")
```

<details>
<summary>Check your prediction</summary>

```text
<p>A &amp; B</p>
```

</details>

## Daily challenge

Return an h1 heading containing the HTML-escaped name.

[challenges/d26.py](../../challenges/d26.py)

```python
def page(name): ...
```

<details>
<summary>Show a hint</summary>

Use escape from the html module before interpolating.

</details>

```bash
python3 study.py 26
```

[Tests](../../tests/d26.py) · [Solution](../../solutions/d26.py)

## Review

Why escape the data before building the page?

<details>
<summary>Answer</summary>

The template markup stays intact and the browser displays the name as text.

</details>

---

[25 · Pandas](../25_pandas/README.md) · [Syllabus](../../README.md#syllabus) · [27 · Python with MongoDB](../27_python_with_mongodb/README.md)
