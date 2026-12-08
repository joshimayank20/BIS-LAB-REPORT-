# Cuckoo Search (CS)

## Problem Statement
Choose the height, width, and thickness of a steel beam to minimize its weight while respecting dimensional bounds and the bending-stress limit.

## Algorithm Overview
Cuckoo Search is a nature-inspired optimization algorithm based on brood parasitism. Candidate solutions are nests. New candidates are generated using Lévy-flight steps; inferior nests may be replaced, and a fraction of nests are abandoned and reinitialized.

## Requirements
Python 3.10+; NumPy

## How to Run
```bash
python cuckoo_search.py
```

## Output
The program prints its optimization result and the student details at the end. The accompanying `output.png` is a terminal-style capture of a successful run.

## Student
- **Name:** Mayank Joshi
- **USN:** 1WA24CS168
