# Author: Ashitey Andrew Armah | Index: 225CS02000198 | Unit Tests for Module 3

import unittest
from modules.module3_belady import analyze_faults_vs_frames

class TestModule3Belady(unittest.TestCase):
    def test_belady_anomaly_detection(self):
        belady_seq = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        analysis = analyze_faults_vs_frames(belady_seq, min_frames=1, max_frames=5)

        self.assertTrue(analysis["belady_detected"])
        self.assertEqual(analysis["anomalies"][0]["from_frames"], 3)
        self.assertEqual(analysis["anomalies"][0]["from_faults"], 9)
        self.assertEqual(analysis["anomalies"][0]["to_frames"], 4)
        self.assertEqual(analysis["anomalies"][0]["to_faults"], 10)

if __name__ == "__main__":
    unittest.main()