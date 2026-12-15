# Author: OWOO FRANCIS NANA KWABLLLA| Index: 225CS02000311 | Module 2: Page Replacement (FIFO, LRU, Optimal, Clock)

def _format_result(algorithm: str, steps: list[dict], faults: int, hits: int) -> dict:
    total = faults + hits
    fault_rate = (faults / total * 100) if total > 0 else 0.0
    hit_rate = (hits / total * 100) if total > 0 else 0.0
    return {
        "algorithm": algorithm,
        "steps": steps,
        "faults": faults,
        "hits": hits,
        "fault_rate": round(fault_rate, 2),
        "hit_rate": round(hit_rate, 2),
    }

def _pad_frames(frames: list[int], num_frames: int) -> list:
    return frames + [None] * (num_frames - len(frames))


def simulate_fifo(reference_string: list[int], num_frames: int) -> dict:
    frames: list[int] = []
    pointer = 0
    steps = []
    faults = 0
    hits = 0

    for step_idx, page in enumerate(reference_string, start=1):
        if page in frames:
            hits += 1
            status = "Hit"
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer + 1) % num_frames

        steps.append(
            {
                "step": step_idx,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("FIFO", steps, faults, hits)


def simulate_lru(reference_string: list[int], num_frames: int) -> dict:
    frames: list[int] = []
    last_used: dict[int, int] = {}
    steps = []
    faults = 0
    hits = 0

    for step_idx, page in enumerate(reference_string, start=1):
        if page in frames:
            hits += 1
            status = "Hit"
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
            else:
                lru_page = min(frames, key=lambda p: last_used[p])
                replace_idx = frames.index(lru_page)
                frames[replace_idx] = page

        last_used[page] = step_idx
        steps.append(
            {
                "step": step_idx,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("LRU", steps, faults, hits)

def simulate_optimal(reference_string: list[int], num_frames: int) -> dict:
    if num_frames <= 0:
        raise ValueError("Number of frames must be at least 1.")

    frames: list[int] = []
    steps = []
    faults = 0
    hits = 0

    for i, page in enumerate(reference_string):
        if page in frames:
            hits += 1
            status = "Hit"
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
            else:
                future = reference_string[i + 1 :]
                farthest_idx = -1
                victim_frame_idx = 0

                for f_idx, loaded_page in enumerate(frames):
                    if loaded_page not in future:
                        victim_frame_idx = f_idx
                        break
                    next_use = future.index(loaded_page)
                    if next_use > farthest_idx:
                        farthest_idx = next_use
                        victim_frame_idx = f_idx

                frames[victim_frame_idx] = page

        steps.append(
            {
                "step": i + 1,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("Optimal", steps, faults, hits)

def simulate_clock(reference_string: list[int], num_frames: int) -> dict:
    if num_frames <= 0:
        raise ValueError("Number of frames must be at least 1.")

    frames: list[int] = []
    ref_bits: list[int] = []
    hand = 0
    steps = []
    faults = 0
    hits = 0

    for step_idx, page in enumerate(reference_string, start=1):
        if page in frames:
            hits += 1
            status = "Hit"
            idx = frames.index(page)
            ref_bits[idx] = 1
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
                ref_bits.append(1)
            else:
                while True:
                    if ref_bits[hand] == 0:
                        frames[hand] = page
                        ref_bits[hand] = 1
                        hand = (hand + 1) % num_frames
                        break
                    else:
                        ref_bits[hand] = 0
                        hand = (hand + 1) % num_frames

        steps.append(
            {
                "step": step_idx,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("Clock", steps, faults, hits)

def run_all_algorithms(reference_string: list[int], num_frames: int) -> dict[str, dict]:
    """Runs all 4 page replacement algorithms on the same input."""
    return {
        "FIFO": simulate_fifo(reference_string, num_frames),
        "LRU": simulate_lru(reference_string, num_frames),
        "Optimal": simulate_optimal(reference_string, num_frames),
        "Clock": simulate_clock(reference_string, num_frames),
    }
