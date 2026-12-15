# Author: Elisha Sedudzi Norvor | Index: 225CS02000157 | Unit Tests for Module 1

import unittest
from modules.module1_tlb import simulate_tlb_translation

class TestModule1TLB(unittest.TestCase):
    def test_hand_worked_tlb_example(self):
        page_table = {1: 5, 2: 8}
        addresses = [1024, 1050, 2048]

        res = simulate_tlb_translation(
            logical_addresses=addresses,
            page_size=1024,
            page_table=page_table,
            tlb_size=2,
            tlb_access_ns=10,
            memory_access_ns=100,
        )

        self.assertEqual(res["tlb_hits"], 1)
        self.assertEqual(res["tlb_misses"], 2)
        self.assertEqual(res["steps"][1]["Physical Address"], 5146)
        self.assertEqual(res["emat_ns"], 176.67)

    def test_page_fault_for_unmapped_page(self):
        res = simulate_tlb_translation([5000], 1024, {1: 5}, tlb_size=2)
        self.assertEqual(res["page_faults"], 1)
        self.assertEqual(res["steps"][0]["Physical Address"], "Fault")

    def test_no_tlb_means_every_access_misses(self):
        res = simulate_tlb_translation([1024, 1050], 1024, {1: 5}, tlb_size=0)
        self.assertEqual(res["tlb_hits"], 0)
        self.assertEqual(res["tlb_misses"], 2)
        self.assertEqual(res["emat_ns"], 210.0)

    def test_lru_eviction_order(self):
        res = simulate_tlb_translation(
            [1024, 2048, 1024, 3072, 2048], 1024, {1: 5, 2: 8, 3: 9}, tlb_size=2
        )
        self.assertEqual(res["tlb_hits"], 1)
        self.assertEqual(res["steps"][3]["TLB Snapshot"], [1, 3])

    def test_invalid_page_size_raises(self):
        with self.assertRaises(ValueError):
            simulate_tlb_translation([100], 0, {})

if __name__ == "__main__":
    unittest.main()