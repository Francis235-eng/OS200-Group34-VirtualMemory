# Author: Elisha Sedudzi Norvor | Index: 225CS0200017 | Shared Utility: JSON Loader

import json
from pathlib import Path

def load_workload(file_path: str | Path) -> dict:
    """Loads and validates a virtual memory workload JSON file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Workload file not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    required_keys = [
        "page_size", "tlb_size", "tlb_access_ns", "memory_access_ns",
        "num_frames", "page_table", "logical_addresses", "reference_string",
    ]
    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing required field '{key}' in {path.name}")

    data["page_table"] = {int(k): int(v) for k, v in data["page_table"].items()}
    return data