import unittest
from pathlib import Path

from tests import load

report = load(30, "report")


class Day30(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(report(iter([])), {"totals": {}, "errors": 0})

    def test_sample_file(self):
        self.assertEqual(
            report(
                iter(
                    (Path(__file__).resolve().parents[1] / "data/orders.jsonl")
                    .read_text(encoding="utf-8")
                    .splitlines()
                )
            ),
            {"totals": {"Ana": 350, "Leo": 0}, "errors": 3},
        )

    def test_invalid_formats(self):
        self.assertEqual(
            report(["", "null", '{"customer":" ","amount":2}', "[]"]),
            {"totals": {}, "errors": 4},
        )

    def test_invalid_amounts(self):
        lines = [
            '{"customer":"X","amount":' + v + "}"
            for v in ("1.5", "false", "null", '"5"')
        ]
        self.assertEqual(report(lines), {"errors": 4, "totals": {}})
