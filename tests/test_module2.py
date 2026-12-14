# Author: FRANCIS OWOO NANA KWABLA | Index: 225CS02000311 | Unit Tests for Module 2

import unittest
from modules.module2_replacement import (
    simulate_fifo,
    simulate_lru,
    simulate_optimal,
    simulate_clock,
)

class TestModule2Replacement(unittest.TestCase):
    def test_textbook_reference_string(self):
        # Classic textbook example with 3 frames
        ref = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
        frames = 3

        self.assertEqual(simulate_fifo(ref, frames)["faults"], 15)
        self.assertEqual(simulate_lru(ref, frames)["faults"], 12)
        self.assertEqual(simulate_optimal(ref, frames)["faults"], 9)
        self.assertEqual(simulate_clock(ref, frames)["faults"], 14)

if __name__ == "__main__":
    unittest.main()
