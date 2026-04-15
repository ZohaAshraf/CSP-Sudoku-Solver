[README (2).md](https://github.com/user-attachments/files/26746309/README.2.md)
# CSP-Sudoku-Solver

A CSP-based Sudoku solver using **Backtracking Search**, **Forward Checking**, and **AC-3** constraint propagation.  
Built for **AI2002 – Artificial Intelligence, Assignment 4** | NUCES Chiniot-Faisalabad Campus | Spring 2026

---

## What is this?

This project models Sudoku as a **Constraint Satisfaction Problem (CSP)** and solves it using:

- **AC-3** – Arc Consistency algorithm to reduce domains before search
- **Backtracking Search** – Depth-first search over variable assignments
- **Forward Checking** – Eliminates values from neighboring domains after each assignment
- **MRV Heuristic** – Picks the variable with the smallest remaining domain first

---

## Project Structure

```
CSP-Sudoku-Solver/
│
├── sudoku_csp.py        # Main solver (AC-3 + Backtracking + Forward Checking)
├── boards/
│   ├── easy.txt
│   ├── medium.txt
│   ├── hard.txt
│   └── veryhard.txt
├── results/
│   └── solutions.txt    # Output solutions for all four boards
└── README.md
```

---

## Input Format

Each board is a `.txt` file with exactly **9 lines**, each containing **9 digits**.  
`0` represents an empty cell.

**Example (`easy.txt`):**
```
004030050
609400000
005100489
000060930
300807002
026040000
453009600
000004705
090050200
```

---

## How to Run

**Requirements:** Python 3.x (no external libraries needed)

```bash
# Clone the repository
git clone https://github.com/your-username/CSP-Sudoku-Solver.git
cd CSP-Sudoku-Solver

# Run the solver on all four boards
python sudoku_csp.py
```

The program will automatically read all four boards and print:
- The solved grid
- Number of `BACKTRACK` calls
- Number of `BACKTRACK` failures

---

## Algorithms Used

### AC-3 (Arc Consistency)
Removes values from variable domains that violate binary constraints, before search begins. Reduces the search space significantly.

### Backtracking Search
Assigns values to variables one at a time. If a conflict is detected, it undoes the last assignment and tries the next value.

### Forward Checking
After each assignment, checks all unassigned neighbors and removes values that would violate constraints. If any domain becomes empty, backtracks immediately.

### MRV (Minimum Remaining Values)
Selects the unassigned variable with the fewest legal values — reduces backtracking.

---

## Results Summary

| Board     | Backtrack Calls | Backtrack Failures |
|-----------|-----------------|--------------------|
| Easy      | low             | very few / 0       |
| Medium    | moderate        | few                |
| Hard      | higher          | some               |
| Very Hard | highest         | most               |

*(Exact numbers printed at runtime)*

---

## Concepts

| Term | Meaning |
|------|---------|
| Variable | Each empty cell (r, c) |
| Domain | Digits 1–9 that can go in that cell |
| Constraint | No two cells in the same row, column, or 3×3 box share a value |

---

## Course Info

| Field | Detail |
|-------|--------|
| Course | AI2002 – Artificial Intelligence |
| Semester | Spring 2026 |
| Campus | NUCES Chiniot-Faisalabad |
| Assignment | 4 – Constraint Satisfaction Problems |

---

## References

- Russell, S. & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach*, 4th ed. Chapter 6: CSPs.
- MIT 6.034 AI Course Notes – AC-3 and Backtracking Search.
