# OS200 Group Project: Virtual Memory Simulator

An interactive Python & Streamlit simulator demonstrating virtual memory management concepts, including TLB address translation, page replacement algorithms (FIFO, LRU, Optimal, Clock), and Belady's Anomaly analysis.

## Setup & Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Francis235-eng/OS200-GroupNN-VirtualMemory.git
   cd OS200-GroupNN-VirtualMemory
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

   ## Running the Simulator
```bash
python -m streamlit run main_app.py
```

## Running Unit Tests
```bash
python -m unittest discover -s tests
```

## Group Members & Module Ownership
- Member 1 (Elisha Norvor Sedudzi — 225CS02000157): Module 1 (`modules/module1_tlb.py`), Unit Tests (`tests/test_module1.py`), & JSON Data Loader (`utils/file_loader.py`)
- Member 2 (Francis Owoo — 225CS02000311): Module 2 (`modules/module2_replacement.py`), Unit Tests (`tests/test_module2.py`), & Core Dashboard UI (`main_app.py`)
- Member 3 (Ashitey Andrew Armah — 225CS02000198): Module 3 (`modules/module3_belady.py`), Unit Tests (`tests/test_module3.py`), Comparison Table, & Documentation (`README.md`)