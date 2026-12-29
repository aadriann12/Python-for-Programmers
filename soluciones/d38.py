async def consultar(ids, buscar):
    import asyncio

    return await asyncio.gather(*(buscar(i) for i in ids))
