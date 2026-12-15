# Shared UI & Visualization Dashboard | Virtual Memory Simulator

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.file_loader import load_workload
from modules.module2_replacement import run_all_algorithms
from modules.module3_belady import analyze_faults_vs_frames

st.set_page_config(page_title="OS Virtual Memory Simulator", layout="wide")
st.title("🖥️ Operating Systems: Virtual Memory Simulator")

# --- SIDEBAR: FILE SELECTION & LIVE PARAMETER CONTROLS ---
st.sidebar.header("1. Load Test Workload")
dataset_map = {
    "Standard Workload (Normal 1)": "data/standard_workload.json",
    "Locality Workload (Normal 2)": "data/locality_workload.json",
    "Belady's Anomaly (Edge Case)": "data/belady_edge_case.json",
}
selected_label = st.sidebar.selectbox("Choose Input File:", list(dataset_map.keys()))
workload = load_workload(dataset_map[selected_label])

st.sidebar.header("2. Live Simulation Parameters")
num_frames = st.sidebar.slider(
    "Physical Frames (Module 2)", min_value=1, max_value=8, value=workload["num_frames"]
)
tlb_size = st.sidebar.slider(
    "TLB Entries Capacity (Module 1)", min_value=0, max_value=8, value=workload["tlb_size"]
)
max_frames_range = st.sidebar.slider(
    "Max Frames for Curve (Module 3)", min_value=4, max_value=10, value=workload["max_frames_range"]
)

st.info(f"**Loaded:** {workload['name']} — {workload['description']}")

all_results = run_all_algorithms(workload["reference_string"], num_frames)

st.subheader("📊 Algorithm Comparison Table (Page Replacement)")
comparison_rows = []
for algo_name, res in all_results.items():
    comparison_rows.append(
        {
            "Algorithm": algo_name,
            "Frames": num_frames,
            "Total References": len(workload["reference_string"]),
            "Page Faults": res["faults"],
            "Page Hits": res["hits"],
            "Fault Rate (%)": res["fault_rate"],
            "Hit Rate (%)": res["hit_rate"],
        }
    )

comp_df = pd.DataFrame(comparison_rows)
st.dataframe(comp_df, width="stretch", hide_index=True)

# --- TABS FOR INDIVIDUAL MODULES ---
tab1, tab2, tab3 = st.tabs(
    [
        "Module 1: Paging & TLB",
        "Module 2: Step-by-Step Replacement",
        "Module 3: Belady's Anomaly & Curves",
    ]
)

# === TAB 2: MODULE 2 ===
with tab2:
    st.markdown("### Step-by-Step Frame Table")
    selected_algo = st.selectbox("Select Algorithm to Inspect:", ["FIFO", "LRU", "Optimal", "Clock"])
    algo_steps = all_results[selected_algo]["steps"]

    # Build a visual grid: rows = frames + status, columns = time steps
    grid_data = {}
    for s in algo_steps:
        col_label = f"T{s['step']} (P:{s['page']})"
        col_values = [f"Frame {f}" if f is not None else "-" for f in s["frames"]]
        col_values.append(s["status"])
        grid_data[col_label] = col_values

    row_labels = [f"Slot {i+1}" for i in range(num_frames)] + ["Result"]
    grid_df = pd.DataFrame(grid_data, index=row_labels)
    st.dataframe(grid_df, use_container_width=True)

    
    def highlight_status(val):
        if val == "Fault":
            return "background-color: #ffcccc; color: #900; font-weight: bold;"
        elif val == "Hit":
            return "background-color: #ccffcc; color: #060; font-weight: bold;"
        return ""

    st.dataframe(grid_df.style.map(highlight_status), use_container_width=True)

# === TAB 3: MODULE 3 ===
with tab3:
    st.markdown("### Page Faults vs. Number of Frames (Belady's Anomaly Detector)")
    belady_res = analyze_faults_vs_frames(
        workload["reference_string"], min_frames=1, max_frames=max_frames_range
    )

    if belady_res["belady_detected"]:
        for a in belady_res["anomalies"]:
            st.error(
                f"🚨 **Belady's Anomaly Detected!** Under FIFO, increasing frames from "
                f"**{a['from_frames']}** to **{a['to_frames']}** increased page faults from "
                f"**{a['from_faults']}** to **{a['to_faults']}** (+{a['increase']} faults)."
            )
    else:
        st.success("✅ No Belady's Anomaly detected in this frame range for FIFO.")



    curve_df = pd.DataFrame(belady_res["curve_data"])

    fig, ax = plt.subplots(figsize=(8, 4))
    for algo in ["FIFO", "LRU", "Optimal", "Clock"]:
        ax.plot(curve_df["Frames"], curve_df[algo], marker="o", linewidth=2, label=algo)

    ax.set_title("Page Faults vs. Physical Frame Count")
    ax.set_xlabel("Number of Physical Frames")
    ax.set_ylabel("Total Page Faults")
    ax.set_xticks(curve_df["Frames"])
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(curve_df, width="stretch", hide_index=True)


