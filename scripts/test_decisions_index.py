#!/usr/bin/env python3
"""Regression tests for scripts/decisions_index.py. Run: scripts/py.sh scripts/test_decisions_index.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import decisions_index as m  # noqa: E402


def fake(rows):
    lines = ["## In force", "", "| ID | Since | In short | Full entry |", "|---|---|---|---|"] + rows
    return {"x": {"lines": lines, "secs": m.split_sections("\n".join(lines))}}


class TableShape(unittest.TestCase):
    def test_good_rows_pass(self):
        data = fake(["| D-1 | 2026-11-01 | A rule. | [below](#decisions) |", "| **Group** | | | |"])
        self.assertEqual(m.table_problems(data), [])

    def test_short_row_is_reported(self):
        data = fake(["| D-198 | 2026-11-29 | A rule with no link cell. |"])
        problems = m.table_problems(data)
        self.assertEqual(len(problems), 1)
        self.assertIn("3 cells, header has 4", problems[0])

    def test_extra_pipe_is_reported(self):
        data = fake(["| D-2 | 2026-11-01 | A rule with a | pipe | [below](#decisions) |"])
        self.assertEqual(len(m.table_problems(data)), 1)

    def test_real_tables_are_well_formed(self):
        self.assertEqual(m.table_problems(m.load()), [])


if __name__ == "__main__":
    unittest.main()
