import asyncio
import unittest

from tests import load


async def fetch(i):
    return i * 2


async def parallel(function):
    pending = 3
    ready = asyncio.Event()

    async def wait_here(i):
        nonlocal pending
        pending -= 1
        if not pending:
            ready.set()
        await ready.wait()
        return i * 2

    return await asyncio.wait_for(function([3, 1, 3], wait_here), timeout=2)


fetch_all = load(29, "fetch_all")


class Day29(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(asyncio.run(fetch_all([], fetch)), [])

    def test_concurrent(self):
        self.assertEqual(asyncio.run(parallel(fetch_all)), [6, 2, 6])

    def test_input_order(self):
        self.assertEqual(asyncio.run(fetch_all([5, 2], fetch)), [10, 4])
