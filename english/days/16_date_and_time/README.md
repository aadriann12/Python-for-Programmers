[15 · Python type errors](../15_python_type_errors/README.md) · [Syllabus](../../README.md#syllabus) · [17 · Exception handling](../17_exception_handling/README.md)

# 16 · Date and time

**datetime, intervals and time zones**

`date` represents a calendar date, `datetime` adds time and `timedelta` measures duration. Subtract dates to find an interval. Include the UTC offset when exchanging events.

## Practice · Time zones

**How do you compare events across time zones?**

Local clock time alone cannot establish event order. Require a UTC offset, parse the input and convert each instant to a shared zone. Conversion may move an event into the previous day.

## Predict the output

Like Java OffsetDateTime, an offset-aware datetime identifies an instant. Observe how the Z suffix is displayed.

```python
from datetime import datetime

print(datetime.fromisoformat("2025-01-01T10:00:00Z"))
```

<details>
<summary>Check your prediction</summary>

```text
2025-01-01 10:00:00+00:00
```

</details>

## Worked example

```python
from datetime import UTC, datetime

source = datetime.fromisoformat("2025-01-02T00:30:00+02:00")
converted = source.astimezone(UTC)
relabeled = source.replace(tzinfo=UTC)
print(converted.isoformat())
print(source == converted, source == relabeled)
```

Output

```text
2025-01-01T22:30:00+00:00
True False
```

Converting subtracts two hours from the clock while preserving the instant. Relabeling preserves the clock reading and changes the instant. Use zoneinfo.ZoneInfo for geographical zones with seasonal changes and an available time zone database.

## Today's challenge

Convert an ISO timestamp with an offset to UTC using isoformat. Raise ValueError for missing time zones.

Complete this definition in [challenges/d16.py](../../challenges/d16.py).

```python
def to_utc(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d16 import to_utc

print(to_utc("2025-01-02T00:30:00+02:00"))
```

Expected output

```text
2025-01-01T22:30:00+00:00
```

<details>
<summary>Show a hint</summary>

Check tzinfo before astimezone to avoid silently using local time.

</details>

```bash
python3 study.py 16
```

[Test cases](../../tests/d16.py) · [Reference solution](../../solutions/d16.py)



## Recall without looking

Are 10:00+02:00 and 08:00Z on the same date equivalent?

<details>
<summary>Check your answer</summary>

Yes. Z denotes UTC and the first clock runs two hours ahead.

</details>

**Go further.** Sort timestamps with different offsets as text and then as UTC instants.

[Python documentation](https://docs.python.org/3/library/datetime.html#datetime.datetime.astimezone)

---

[15 · Python type errors](../15_python_type_errors/README.md) · [Syllabus](../../README.md#syllabus) · [17 · Exception handling](../17_exception_handling/README.md)
