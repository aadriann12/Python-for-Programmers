[37 · Functions and decorators](../37_functions_and_decorators/README.md) · [Syllabus](../../README.md#syllabus)

# 38 · Asynchronous concurrency

**How can waits overlap while preserving input order?**

A coroutine yields control when suspended at await. Awaiting each request in a loop starts the next only after the previous one finishes. Passing several coroutines to gather lets their waits overlap. Bound concurrency for large workloads.

## Predict the output

Calling an async Python function produces a coroutine. The run function manages the event loop and returns its result.

```python
import asyncio

print(asyncio.run(asyncio.sleep(0, result=42)))
```

<details>
<summary>Check your prediction</summary>

```text
42
```

</details>

## Worked example

```python
import asyncio


async def query(name, delay):
    await asyncio.sleep(delay)
    return name.upper()


async def main():
    responses = await asyncio.gather(query("a", 0.01), query("b", 0))
    print(responses)


asyncio.run(main())
```

Output

```text
['A', 'B']
```

Even when B finishes first it keeps second position. Use asyncio.run from a script. Inside an existing loop use await. Long CPU work on the loop thread would block other tasks.

## Today's challenge

Write an async function calling fetch concurrently for every ID. Return a list in input order including duplicates.

Complete this definition in [challenges/d38.py](../../challenges/d38.py).

```python
async def fetch_all(ids, fetch): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d38 import fetch_all

import asyncio


async def fetch(i):
    return i * 2


print(asyncio.run(fetch_all([3, 1, 3], fetch)))
```

Expected output

```text
[6, 2, 6]
```

<details>
<summary>Show a hint</summary>

Expand one coroutine per ID into gather with a star. The test waits for three searches to start before letting any finish.

</details>

```bash
python3 study.py 38
```

[Test cases](../../tests/d38.py) · [Reference solution](../../solutions/d38.py)



## Recall without looking

What happens by default when one coroutine fails?

<details>
<summary>Check your answer</summary>

The first exception propagates to the caller. Gather does not automatically cancel its siblings on that failure. Explore TaskGroup for coordinated cancellation.

</details>

**Go further.** Limit concurrency with asyncio.Semaphore(2) and measure peak active requests without relying on elapsed time.

[Python documentation](https://docs.python.org/3/library/asyncio-task.html#running-tasks-concurrently)

---

[37 · Functions and decorators](../37_functions_and_decorators/README.md) · [Syllabus](../../README.md#syllabus)
