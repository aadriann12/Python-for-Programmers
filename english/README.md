# Python for Programmers

[Español](../README.md) · **English**

**Learn Python in 30 days through the programming language you already know.** Discover which habits carry over, where your intuition can mislead you and how to write idiomatic Python.

[Start now](days/01_introduction_to_python/README.md) · [Choose your language](#choose-your-language) · [Take the diagnostic](guides/diagnostic.md) · [Syllabus](#syllabus) · [Final project](#final-project)

**Python 3.11+** · 30 topics + 8 bonus challenges · 133 automated tests · 2 workshops · Optional pandas example

## What does this print?

```python
board = [[0] * 3] * 2
board[0][1] = 7
print(board)
```

<details>
<summary>Reveal the answer and fix</summary>

```text
[[0, 7, 0], [0, 7, 0]]
```

One edit changed both rows. Multiplying the outer list repeated a reference to the same inner list. Create a fresh row on each iteration instead.

```python
board = [[0] * 3 for _ in range(2)]
board[0][1] = 7
print(board)  # [[0, 7, 0], [0, 0, 0]]
```

Try the [day 5 challenge](days/05_lists/README.md).

</details>

## Choose your language

Each track compares the same problem in two languages and suggests five lessons to start with.

| Your background | Start by comparing |
| --- | --- |
| [JavaScript](tracks/javascript.md) · [TypeScript](tracks/typescript.md) | Missing values, objects, annotations and promises |
| [Java](tracks/java.md) · [Kotlin](tracks/kotlin.md) · [C#](tracks/csharp.md) | Streams, LINQ, data classes and nulls |
| [PHP](tracks/php.md) · [Ruby](tracks/ruby.md) | Keys, collections and truthiness |
| [C](tracks/c.md) · [C++](tracks/cpp.md) · [Rust](tracks/rust.md) | Division, copying, resources and iterators |
| [Go](tracks/go.md) · [Swift](tracks/swift.md) | Maps, errors, optionals and value semantics |

**Coming from another language?** Take the [five-question diagnostic](guides/diagnostic.md) or browse the [comparison guide](comparisons.md).

## Your first challenge

1. [Set up Python](guides/start.md) and clone the repository or extract the ZIP from **Code → Download ZIP**.
2. Open [Equality and identity](days/01_introduction_to_python/README.md) and predict the result before revealing it.
3. Replace `raise NotImplementedError` in [challenges/d01.py](challenges/d01.py) with your implementation.
4. From the repository root, enter the English folder once. Run all English course commands there.

```bash
cd english
python3 study.py 1
python3 study.py 1 --hint
python3 study.py --progress
```

On Windows use `py -3` in place of `python3`. Progress comes from your local files. Read the [tests](tests/d01.py) when something fails and compare with the [reference](solutions/d01.py) after solving it.

## Syllabus

The 30 days follow the order of [30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python). Each topic has its own folder. Exercises 31 through 38 are optional.

| Day and topic | Coverage | Challenge |
| --- | --- | --- |
| [01 · Introduction to Python](days/01_introduction_to_python/README.md) | Interpreter, scripts, names and identity | [Practice](challenges/d01.py) |
| [02 · Variables and built-in functions](days/02_variables_and_built_in_functions/README.md) | Assignment, types, conversion and defaults | [Practice](challenges/d02.py) |
| [03 · Operators](days/03_operators/README.md) | Arithmetic, comparison and logic | [Practice](challenges/d03.py) |
| [04 · Strings](days/04_strings/README.md) | Unicode, methods, formatting and slices | [Practice](challenges/d04.py) |
| [05 · Lists](days/05_lists/README.md) | Indexing, mutation and copying | [Practice](challenges/d05.py) |
| [06 · Tuples](days/06_tuples/README.md) | Immutability, packing and unpacking | [Practice](challenges/d06.py) |
| [07 · Sets](days/07_sets/README.md) | Uniqueness, membership and operations | [Practice](challenges/d07.py) |
| [08 · Dictionaries](days/08_dictionaries/README.md) | Keys, values and safe lookups | [Practice](challenges/d08.py) |
| [09 · Conditionals](days/09_conditionals/README.md) | Branches, short-circuiting and bounds | [Practice](challenges/d09.py) |
| [10 · Loops](days/10_loops/README.md) | for, while, range, enumerate and zip | [Practice](challenges/d10.py) |
| [11 · Functions](days/11_functions/README.md) | Parameters, returns and optional arguments | [Practice](challenges/d11.py) |
| [12 · Modules](days/12_modules/README.md) | Imports, standard library and paths | [Practice](challenges/d12.py) |
| [13 · List comprehensions](days/13_list_comprehensions/README.md) | Transformation, filtering and expressions | [Practice](challenges/d13.py) |
| [14 · Higher-order functions](days/14_higher_order_functions/README.md) | Callbacks, lambda, map, filter and sorted | [Practice](challenges/d14.py) |
| [15 · Python type errors](days/15_python_type_errors/README.md) | TypeError, conversion and validation | [Practice](challenges/d15.py) |
| [16 · Date and time](days/16_date_and_time/README.md) | datetime, intervals and time zones | [Practice](challenges/d16.py) |
| [17 · Exception handling](days/17_exception_handling/README.md) | try, except, else, finally and raise | [Practice](challenges/d17.py) |
| [18 · Regular expressions](days/18_regular_expressions/README.md) | Patterns, search and validation | [Practice](challenges/d18.py) |
| [19 · File handling](days/19_file_handling/README.md) | Opening, reading, writing and closing | [Practice](challenges/d19.py) |
| [20 · Python package manager](days/20_python_package_manager/README.md) | pip, dependencies and pyproject.toml | [Practice](challenges/d20.py) |
| [21 · Classes and objects](days/21_classes_and_objects/README.md) | Instances, attributes, methods and dataclasses | [Practice](challenges/d21.py) |
| [22 · Web scraping](days/22_web_scraping/README.md) | HTML, tags and attributes | [Practice](challenges/d22.py) |
| [23 · Virtual environments](days/23_virtual_environments/README.md) | venv, activation and interpreters | [Practice](challenges/d23.py) |
| [24 · Statistics](days/24_statistics/README.md) | Mean, median and outliers | [Practice](challenges/d24.py) |
| [25 · Pandas](days/25_pandas/README.md) | DataFrames, selection and grouping | [Practice](challenges/d25.py) |
| [26 · Python web development](days/26_python_web_development/README.md) | HTTP, routes and HTML | [Practice](challenges/d26.py) |
| [27 · Python with MongoDB](days/27_python_with_mongodb/README.md) | Documents, collections and queries | [Practice](challenges/d27.py) |
| [28 · Consuming APIs](days/28_consuming_apis/README.md) | Requests, HTTP status and JSON | [Practice](challenges/d28.py) |
| [29 · Building APIs](days/29_building_apis/README.md) | Endpoints, methods and responses | [Practice](challenges/d29.py) |
| [30 · Conclusions and final project](days/30_conclusions_and_final_project/README.md) | Integration, validation and review | [Practice](challenges/d30.py) |

[Review workshops](guides/review.md)

### Bonus challenges

| Day and topic | Coverage | Challenge |
| --- | --- | --- |
| [31 · Generators](days/31_generators/README.md) | Optional | [Practice](challenges/d31.py) |
| [32 · Objects and protocols](days/32_objects_and_protocols/README.md) | Optional | [Practice](challenges/d32.py) |
| [33 · Counting events](days/33_counting_events/README.md) | Optional | [Practice](challenges/d33.py) |
| [34 · CSV and money](days/34_csv_and_money/README.md) | Optional | [Practice](challenges/d34.py) |
| [35 · JSON and pattern matching](days/35_json_and_pattern_matching/README.md) | Optional | [Practice](challenges/d35.py) |
| [36 · SQLite parameters](days/36_sqlite_parameters/README.md) | Optional | [Practice](challenges/d36.py) |
| [37 · Functions and decorators](days/37_functions_and_decorators/README.md) | Optional | [Practice](challenges/d37.py) |
| [38 · Asynchronous concurrency](days/38_asynchronous_concurrency/README.md) | Optional | [Practice](challenges/d38.py) |

## Final project

Build a [command-line tool](days/30_conclusions_and_final_project/README.md) to read JSON Lines orders, group amounts in cents and count invalid records without interrupting processing. Try the [sample file](data/orders.jsonl) from day one.

```bash
python3 cli.py data/orders.jsonl --solution
```

```json
{"errors": 3, "totals": {"Ana": 350, "Leo": 0}}
```

Remove `--solution` to try your own implementation and follow the [review checklist](guides/review.md#final-review).

## Contribute

[Suggest a track, clarify an explanation or add a test](CONTRIBUTING.md). Explore the [official tutorial](https://docs.python.org/3/tutorial/) and [standard library](https://docs.python.org/3/library/).

The 30-day format draws inspiration from [30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python) by Asabeneh Yetayeh. This course adapts the learning path for people who already program in other languages.
