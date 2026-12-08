# Grey Wolf Optimizer (GWO)

## Problem Statement
Allocate 850 MW of demand among three generators at minimum fuel cost, subject to generator output limits.

## Algorithm Overview
Grey Wolf Optimizer models the leadership hierarchy and hunting behaviour of grey wolves. The best three candidate solutions are alpha, beta, and delta. Other wolves update their positions relative to these leaders while the control parameter decreases over iterations.

## Requirements
Python 3.10+; NumPy

## How to Run
```bash
python grey_wolf_optimizer.py
```

## Output
The program prints its optimization result and the student details at the end. The accompanying `output.png` is a terminal-style capture of a successful run.

## Student
- **Name:** Mayank Joshi
- **USN:** 1WA24CS168
