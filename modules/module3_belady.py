# Author: Ashitey Andrew Armah | Index: 225CS02000198 | Module 3: Belady's Anomaly & Faults vs Frames

from modules.module2_replacement import run_all_algorithms

def analyze_faults_vs_frames(
    reference_string: list[int], min_frames: int = 1, max_frames: int = 6
) -> dict:
    """
    Evaluates FIFO, LRU, Optimal, and Clock across a range of frame counts
    and detects whether Belady's Anomaly occurs under FIFO.
    """
    if min_frames < 1 or max_frames < min_frames:
        raise ValueError("Invalid frame range specified.")
    
    curve_data = []
    anomalies = []
    prev_fifo_faults = None
    prev_frame_count = None

    for frames in range(min_frames, max_frames + 1):
        results = run_all_algorithms(reference_string, frames)
        fifo_faults = results["FIFO"]["faults"]

        curve_data.append(
            {
                "Frames": frames,
                "FIFO": fifo_faults,
                "LRU": results["LRU"]["faults"],
                "Optimal": results["Optimal"]["faults"],
                "Clock": results["Clock"]["faults"],
            }
        )

        if prev_fifo_faults is not None and fifo_faults > prev_fifo_faults:
            anomalies.append(
                {
                    "from_frames": prev_frame_count,
                    "from_faults": prev_fifo_faults,
                    "to_frames": frames,
                    "to_faults": fifo_faults,
                    "increase": fifo_faults - prev_fifo_faults,
                }
            )

        prev_fifo_faults = fifo_faults
        prev_frame_count = frames

    return {
        "curve_data": curve_data,
        "belady_detected": len(anomalies) > 0,
        "anomalies": anomalies,
    }