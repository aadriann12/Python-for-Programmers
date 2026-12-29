[21 · Classes and objects](../21_classes_and_objects/README.md) · [Syllabus](../../README.md#syllabus) · [23 · Virtual environments](../23_virtual_environments/README.md)

# 22 · Web scraping

**HTML, tags and attributes**

Separate downloading from parsing. Practice with local HTML for repeatable offline tests. HTMLParser emits start, content and end events. Respect site terms and rate limits on live pages.

## Predict the output

```python
from html.parser import HTMLParser


class Tags(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag, dict(attrs))


Tags().feed('<a href="/blog">Blog</a>')
```

<details>
<summary>Check your prediction</summary>

```text
a {'href': '/blog'}
```

</details>

## Daily challenge

Extract nonempty href values from anchor tags in order, preserving duplicates.

[challenges/d22.py](../../challenges/d22.py)

```python
def links(html): ...
```

<details>
<summary>Show a hint</summary>

Convert attributes to a dictionary inside handle_starttag.

</details>

```bash
python3 study.py 22
```

[Tests](../../tests/d22.py) · [Solution](../../solutions/d22.py)

## Review

What if a page changes the visible text but keeps the href?

<details>
<summary>Answer</summary>

The result stays the same because we only read start tag attributes.

</details>

---

[21 · Classes and objects](../21_classes_and_objects/README.md) · [Syllabus](../../README.md#syllabus) · [23 · Virtual environments](../23_virtual_environments/README.md)
