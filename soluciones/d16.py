def en_utc(texto):
    from datetime import UTC, datetime

    fecha = datetime.fromisoformat(texto)
    if fecha.tzinfo is None:
        raise ValueError("Falta la zona")
    return fecha.astimezone(UTC).isoformat()
