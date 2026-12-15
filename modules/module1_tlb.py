

# Author: Elisha Sedudzi Norvor | Index: 225CS0200017 | Module 1: Paging Address Translation with TLB

from collections import OrderedDict

def simulate_tlb_translation(
    logical_addresses: list[int],
    page_size: int,
    page_table: dict[int, int],
    tlb_size: int = 4,
    tlb_access_ns: float = 10.0,
    memory_access_ns: float = 100.0,
) -> dict:
    if page_size <= 0:
        raise ValueError("Page size must be greater than 0.")
    
    tlb: OrderedDict[int, int] = OrderedDict()
    steps = []
    tlb_hits = 0
    tlb_misses = 0
    page_faults = 0
    total_time_ns = 0.0

    for idx, logical_addr in enumerate(logical_addresses, start=1):
        page_num = logical_addr // page_size
        offset = logical_addr % page_size

        if tlb_size > 0 and page_num in tlb:
            tlb.move_to_end(page_num)
            frame_num = tlb[page_num]
            physical_addr = (frame_num * page_size) + offset
            status = "TLB Hit"
            access_time = tlb_access_ns + memory_access_ns
            tlb_hits += 1
        else:
            tlb_misses += 1
            if page_num in page_table:
                frame_num = page_table[page_num]
                physical_addr = (frame_num * page_size) + offset
                status = "TLB Miss (Page Table Hit)"
                access_time = tlb_access_ns + 2 * memory_access_ns
                if tlb_size > 0:
                    if len(tlb) >= tlb_size:
                        tlb.popitem(last=False)
                    tlb[page_num] = frame_num
            else:
                frame_num = None
                physical_addr = None
                status = "Page Fault (Not in Page Table)"
                access_time = None
                page_faults += 1

        if access_time is not None:
            total_time_ns += access_time

        steps.append({
            "Step": idx,
            "Logical Address": logical_addr,
            "Page #": page_num,
            "Offset": offset,
            "Status": status,
            "Frame #": frame_num if frame_num is not None else "N/A",
            "Physical Address": physical_addr if physical_addr is not None else "Fault",
            "Access Time (ns)": access_time if access_time is not None else "N/A",
            "TLB Snapshot": list(tlb.keys()),
        })

    total_lookups = len(logical_addresses)
    translated = total_lookups - page_faults
    tlb_hit_ratio = round((tlb_hits / total_lookups) * 100, 2) if total_lookups else 0.0
    emat_ns = round(total_time_ns / translated, 2) if translated else 0.0

    return {
        "steps": steps,
        "tlb_hits": tlb_hits,
        "tlb_misses": tlb_misses,
        "page_faults": page_faults,
        "tlb_hit_ratio": tlb_hit_ratio,
        "emat_ns": emat_ns,
    }