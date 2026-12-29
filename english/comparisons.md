# From familiar code to idiomatic Python

[Back to the course](README.md)

## 1. Extract active customers’ names

Assume every record contains a boolean flag and a name. With Ada active, Luis inactive and Eva active, expect Ada and Eva in that order.

**Java 17** with a Customer record

```java
var names = customers.stream()
    .filter(Customer::active)
    .map(Customer::name)
    .toList();
```

**JavaScript**

```js
const names = customers.filter(c => c.active).map(c => c.name);
```

**PHP 8** with associative arrays

```php
$names = array_column(
    array_filter($customers, fn($c) => $c['active']),
    'name'
);
```

**Python** with dictionaries

```python
customers = [
    {"name": "Ada", "active": True},
    {"name": "Luis", "active": False},
    {"name": "Eva", "active": True},
]
names = [c["name"] for c in customers if c["active"]]
```

Read from the middle. Iterate, filter, then extract the name. A missing key raises KeyError. Use `c.get("active", False)` only if missing flags mean inactive.

For the first match, avoid building the entire list.

```python
first = next((c["name"] for c in customers if c["active"]), None)
```

The parentheses create a generator and next requests one item. The default avoids StopIteration when nobody matches. Practice on days [13](days/13_list_comprehensions/README.md) and [31](days/31_generators/README.md).

## 2. Accumulate amounts in cents

| Language | Update a total |
| --- | --- |
| Java | `totals.merge(id, amount, Integer::sum)` |
| JavaScript | `totals.set(id, (totals.get(id) ?? 0) + amount)` |
| PHP | `$totals[$id] = ($totals[$id] ?? 0) + $amount` |
| Python | `totals[key] = totals.get(key, 0) + amount` |

You can also express initialization once.

```python
from collections import defaultdict

totals = defaultdict(int)
for customer, amount in [("Ana", 100), ("Ana", 50)]:
    totals[customer] += amount
print(dict(totals))
```

Reading `totals["Eva"]` inserts a zero. Calling `totals.get("Eva")` returns None without insertion. Decide if a lookup should change the [final report](days/30_conclusions_and_final_project/README.md).

## 3. Everyday operations

| Operation | Java | JS | PHP | Python |
| --- | --- | --- | --- | --- |
| Length | `xs.size()` | `xs.length` | `count($xs)` | `len(xs)` |
| Append | `xs.add(x)` | `xs.push(x)` | `$xs[] = $x` | `xs.append(x)` |
| Membership | `xs.contains(x)` | `xs.includes(x)` | `in_array($x, $xs, true)` | `x in xs` |
| Key present | `m.containsKey(k)` | `m.has(k)` | `array_key_exists($k, $m)` | `k in m` |
| Errors | catch | catch | catch | except |
| Receiver | this | this | $this | explicit self |
| Packages | Maven | npm | Composer | pip inside a virtual environment |

Check return values before chaining. JavaScript push returns the new length, Python append returns None and Java ArrayList.add returns true.

## 4. From static methods to modules

Instead of grouping static utilities in a Java class, define functions directly in a Python file. From the English directory run

```bash
python3 -c "from solutions.d03 import clock; print(clock(-1))"
```

Expect `(-1, 1439)`. The file d03.py is the module. See the main guard in [cli.py](cli.py) for startup without import side effects. Follow the [environment guide](guides/start.md#virtual-environments) to isolate packages.

## 5. Choose the right tool

| Familiar pattern | Python | Check |
| --- | --- | --- |
| C++ vector or Swift Array | `xs.copy()` | Nested items are shared. |
| Go map lookup with presence | `m.get(k), k in m` | Present keys can hold None. |
| Rust Option or Kotlin nullable type | `T \| None` | Annotations do not enforce unwrapping. |
| LINQ Where and Select | `(f(x) for x in xs if p(x))` | Generators are consumed. |
| Ruby compact | `[x for x in xs if x is not None]` | Keep zero and false. |
| C strlen for UTF-8 without null bytes | `len(s.encode("utf-8"))` | Bytes differ from code points. |
| Optional TypeScript field | `NotRequired[str]` in TypedDict | Missing and null differ. |

[Choose a track](README.md#choose-your-language) · [Diagnostic](guides/diagnostic.md)
