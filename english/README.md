# Python for Programmers

[Español](../README.md) · **English**

**Learn Python in 30 days through the programming language you already know.** Discover which habits carry over, where your intuition can mislead you and how to write idiomatic Python.

[Start now](days/01.md) · [Choose your language](#choose-your-language) · [Take the diagnostic](guides/diagnostic.md) · [Syllabus](#syllabus) · [Final project](#final-project)

**Python 3.11+** · 30 challenges · 109 automated tests · 2 workshops · Standard library only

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

Try the [day 5 challenge](days/05.md).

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
2. Open [Equality and identity](days/01.md) and predict the result before revealing it.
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

Each lesson includes a prediction, worked example, challenge, hint, recall question and optional extension.

### 1. Values and collections

| Lesson | Key question | Challenge |
| --- | --- | --- |
| [01 · Equality and identity](days/01.md) | Why did my copy change? | [Practice](challenges/d01.py) |
| [02 · The disappearing zero](days/02.md) | When does zero mean something different from missing? | [Practice](challenges/d02.py) |
| [03 · Division and remainder](days/03.md) | Which day contains the minute before midnight? | [Practice](challenges/d03.py) |
| [04 · Text and slicing](days/04.md) | How can you mask a code without calculating offsets? | [Practice](challenges/d04.py) |
| [05 · Shared lists](days/05.md) | How do you build independent rows? | [Practice](challenges/d05.py) |
| [06 · Unpacking](days/06.md) | How do you separate variable-length fields? | [Practice](challenges/d06.py) |
| [07 · Sets and permissions](days/07.md) | Which permissions are missing? | [Practice](challenges/d07.py) |
| [08 · Dictionaries and absence](days/08.md) | How do you distinguish a missing key from an explicit value? | [Practice](challenges/d08.py) |
| [09 · Chained comparisons](days/09.md) | Why can a valid Python index be invalid in your API? | [Practice](challenges/d09.py) |
| [10 · Iteration without counters](days/10.md) | How do you catch misaligned columns? | [Practice](challenges/d10.py) |

[Workshop 1 · Access audit](guides/review.md#workshop-1)

### 2. Functions and data streams

| Lesson | Key question | Challenge |
| --- | --- | --- |
| [11 · Mutable defaults](days/11.md) | Why does a function remember earlier calls? | [Practice](challenges/d11.py) |
| [12 · Modules and paths](days/12.md) | How do you separate reusable code from startup? | [Practice](challenges/d12.py) |
| [13 · Comprehensions](days/13.md) | How do you translate filter and map? | [Practice](challenges/d13.py) |
| [14 · Stable sorting](days/14.md) | How do you mix ascending and descending order? | [Practice](challenges/d14.py) |
| [15 · Runtime types](days/15.md) | What does a type annotation guarantee? | [Practice](challenges/d15.py) |
| [16 · Time zones](days/16.md) | How do you compare events across time zones? | [Practice](challenges/d16.py) |
| [17 · Precise exception handling](days/17.md) | Which exceptions belong in your contract? | [Practice](challenges/d17.py) |
| [18 · Whole-string regex validation](days/18.md) | Does your pattern validate the whole identifier? | [Practice](challenges/d18.py) |
| [19 · Files and resources](days/19.md) | How do you read large files and close them reliably? | [Practice](challenges/d19.py) |
| [20 · Generators](days/20.md) | How do you handle a stream of unknown size? | [Practice](challenges/d20.py) |

[Workshop 2 · Sensor readings](guides/review.md#workshop-2)

### 3. Models and applications

| Lesson | Key question | Challenge |
| --- | --- | --- |
| [21 · Data classes](days/21.md) | Does every model need a handwritten constructor? | [Practice](challenges/d21.py) |
| [22 · Objects and protocols](days/22.md) | What makes an object work in a loop? | [Practice](challenges/d22.py) |
| [23 · Environments and packages](days/23.md) | Which interpreter actually runs your project? | [Practice](challenges/d23.py) |
| [24 · Counting events](days/24.md) | How do you count events and resolve ties? | [Practice](challenges/d24.py) |
| [25 · CSV and money](days/25.md) | How do you sum amounts when text contains commas? | [Practice](challenges/d25.py) |
| [26 · JSON and pattern matching](days/26.md) | How do you dispatch JSON events? | [Practice](challenges/d26.py) |
| [27 · SQLite parameters](days/27.md) | Where does a query end and its data begin? | [Practice](challenges/d27.py) |
| [28 · Functions and decorators](days/28.md) | How do you add behavior across functions? | [Practice](challenges/d28.py) |
| [29 · Asynchronous concurrency](days/29.md) | How can waits overlap while preserving input order? | [Practice](challenges/d29.py) |
| [30 · Final project · Order report](days/30.md) | How do you turn orders into a reliable report? | [Practice](challenges/d30.py) |

## Final project

Build a [command-line tool](days/30.md) to read JSON Lines orders, group amounts in cents and count invalid records without interrupting processing. Try the [sample file](data/orders.jsonl) from day one.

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
