# Shared UI & Visualization Dashboard | Virtual Memory Simulator

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.file_loader import load_workload
from modules.module2_replacement import run_all_algorithms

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
