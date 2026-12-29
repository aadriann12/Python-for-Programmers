[20 · Python package manager](../20_python_package_manager/README.md) · [Syllabus](../../README.md#syllabus) · [22 · Web scraping](../22_web_scraping/README.md)

# 21 · Classes and objects

**Instances, attributes, methods and dataclasses**

`class` defines a type. When you create an instance, `__init__` initializes its attributes. Methods receive the instance as `self`. A dataclass generates some of this code from declared fields.

## Practice · Data classes

**Does every model need a handwritten constructor?**

A dataclass uses annotated fields to generate initialization and other operations. A property derives a value without storing a second version. Python supplies the instance as the first method argument, conventionally named self.

## Predict the output

Compare Java records and Kotlin data classes. What happens to two separately constructed points?

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int


print(Point(1) == Point(1))
```

<details>
<summary>Check your prediction</summary>

```text
True
```

</details>

## Worked example

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Rectangle:
    width: int
    height: int

    @property
    def area(self) -> int:
        return self.width * self.height


r = Rectangle(3, 4)
print(r, r.area, r == Rectangle(3, 4))
```

Output

```text
Rectangle(width=3, height=4) 12 True
```

Access area without parentheses. The calculation runs when you read the attribute. Frozen instances reject normal field assignments but mutable objects inside them can still change.

## Today's challenge

Define a frozen Order dataclass with integer fields price and units. Its total property multiplies them. Use cents.

Complete this definition in [challenges/d21.py](../../challenges/d21.py).

```python
class Order: ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d21 import Order

print(Order(price=120, units=3).total)
```

Expected output

```text
360
```

<details>
<summary>Show a hint</summary>

Put the decorator above the class. Define the property inside the class alongside the fields.

</details>

```bash
python3 study.py 21
```

[Test cases](../../tests/d21.py) · [Reference solution](../../solutions/d21.py)



## Recall without looking

Where could you validate positive units during construction?

<details>
<summary>Check your answer</summary>

The generated initializer invokes __post_init__ after setting the fields. Raise ValueError there if appropriate.

</details>

**Go further.** Use dataclasses.replace to change the units in a new order without changing the original.

[Python documentation](https://docs.python.org/3/library/dataclasses.html)


**Optional practice** · [32 · Objects and protocols](../32_objects_and_protocols/README.md)

---

[20 · Python package manager](../20_python_package_manager/README.md) · [Syllabus](../../README.md#syllabus) · [22 · Web scraping](../22_web_scraping/README.md)
