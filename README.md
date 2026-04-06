# CS480 - Introduction to Artificial Intelligence (Fall 2025)

Programming assignments for CS480 at IIT.

## Assignments

### Programming Assignment 01 — Tic-Tac-Toe with Minimax
An adversarial search agent that plays Tic-Tac-Toe using Minimax (with optional alpha-beta pruning). Supports human vs. computer and computer vs. computer modes.

```bash
python cs480_P01_A20505209.py <algorithm> <first> <mode>
# algorithm: 1 = MiniMax, 2 = MiniMax with alpha-beta pruning
# first: X or O (who moves first)
# mode: 1 = human vs computer, 2 = computer vs computer
```

### Programming Assignment 02 — National Parks Trip Planner
A constraint-satisfaction / backtracking search agent that plans a cross-country road trip through U.S. states, maximizing national park visits while traversing geographic zones.

```bash
python cs480_P02_A20505209.py <initial_state> <min_parks>
# initial_state: starting U.S. state (e.g., IL)
# min_parks: minimum number of national parks to visit
```
