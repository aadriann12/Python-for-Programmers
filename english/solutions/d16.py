def to_utc(text):
    from datetime import UTC, datetime

    date = datetime.fromisoformat(text)
    if date.tzinfo is None:
        raise ValueError("Missing time zone")
    return date.astimezone(UTC).isoformat()
