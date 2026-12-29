async def fetch_all(ids, fetch):
    import asyncio

    return await asyncio.gather(*(fetch(i) for i in ids))
