# Parallel Cellular Algorithms and Programs

## Problem Statement
Use a parallel cellular genetic algorithm on a two-dimensional grid to solve a 3-SAT instance by maximizing the number of satisfied clauses.

## Algorithm Overview
A cellular evolutionary algorithm places candidate assignments on a two-dimensional grid. Each cell interacts with a local von Neumann neighborhood. Offspring are created using local recombination and mutation, then improved with a greedy bit-flip step. Fitness evaluation and cell updates are parallelized with a thread pool.

## Requirements
Python 3.10+; NumPy

## How to Run
```bash
python parallel_cellular_algorithm.py
```

## Output
The program prints its optimization result and the student details at the end. The accompanying `output.png` is a terminal-style capture of a successful run.

## Student
- **Name:** Mayank Joshi
- **USN:** 1WA24CS168
