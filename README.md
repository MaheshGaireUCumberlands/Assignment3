# Assignment 3: Hashing & Quicksort Empirical Analysis

## Overview
This repository contains Python implementations and empirical analysis for:

- Universal hashing
- Hash table with chaining
- Deterministic quicksort
- Randomized quicksort
- Benchmark comparison between the two quicksort strategies

It also includes a detailed report and supporting materials.

---

## Project Structure
```
Assignment3/
│
├── universal_hash.py
├── hash_table_chaining.py
├── quicksort_deterministic.py
├── quicksort_randomized.py
├── quicksort_empirical.py
│
├── report.docx
└── README.md
```

---

## How to Run the Code
### Run Hash Table Implementation
```
python3 hash_table_chaining.py
```

### Run Quicksort Benchmarks
```
python3 quicksort_empirical.py
```

This will output timing comparisons between deterministic and randomized quicksort on random, sorted, and reverse-sorted inputs.

---

## ⚠️ Known Issue: RecursionError on Deterministic Quicksort

The **deterministic quicksort** implementation uses the **first element as the pivot**, which performs poorly on already sorted or nearly sorted inputs.

When benchmarking with sorted arrays of larger sizes (typically ≥ 2000), Python may throw:

```
RecursionError: maximum recursion depth exceeded
```

### Why this happens
- Deterministic quicksort degrades to **O(n²)** on sorted or reverse-sorted input.
- Partitioning becomes extremely unbalanced.
- Python’s recursion limit (~1000) is exceeded during deep recursion.

### How to Resolve / Mitigate
#### **Option 1 — Increase Recursion Limit**
Add this in `quicksort_empirical.py`:
```python
import sys
sys.setrecursionlimit(10000)
```
⚠️ Only recommended for controlled academic experiments.

#### **Option 2 — Use Randomized Quicksort**
Randomized quicksort avoids worst-case behavior on sorted data and is more stable for empirical evaluation.

Randomized quicksort is already part of this project and is the recommended practical approach.

---

## Summary of Findings
- Randomized quicksort performs consistently across all input types.
- Deterministic quicksort performs well on random inputs but **fails on sorted input**.
- Universal hashing provides collision-resistant hashing and improves average-case behavior.
- Hash table with chaining handles collisions efficiently and performs well with a suitable load factor.

---

## Requirements
- Python 3.8+
- No external dependencies required

---

## Author
Mahesh Gaire

