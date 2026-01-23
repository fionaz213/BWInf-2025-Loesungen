# Bundeswettbewerb Informatik (BWInf) – Solutions

This repository contains my solutions and documentation for the **Bundeswettbewerb Informatik** (Round 1). The project consists of 5 algorithmic tasks solving problems ranging from computational geometry to combinatorial optimization.

**Language:** Python 3
**Visualization:** Matplotlib

## Project Structure

For each task, you will find the source code in the corresponding folder and a detailed PDF explanation of the algorithm and complexity analysis.

| Task | Topic | Algorithm / Technique | Documentation |
| :--- | :--- | :--- | :--- |
| **1. Drehfreudig** | Tree Structures | Recursive Parsing & Tree Traversal | [View PDF](./Aufgabe1.pdf) |
| **2. Choreograph** | Graph Theory | BFS (Cycle Detection) & Dynamic Programming | [View PDF](./Aufgabe2.pdf) |
| **3. Nasser Hund** | Comp. Geometry | Euclidean Distance & Segment-to-Segment Logic | [View PDF](./Aufgabe3.pdf) |
| **4. Bibertomograph**| Constraint Satisfaction | Backtracking with Pruning & Bitmasks | [View PDF](./Aufgabe4.pdf) |
| **5. Großstadtbauern**| Scheduling/Optimization | Combinatorics (`itertools`) & Heuristic Search | [View PDF](./Aufgabe5.pdf) |

---

## Task Details

### Aufgabe 1: Drehfreudig (Tree Rotation Analysis)
**Problem:** Given a tree structure represented by nested parentheses (e.g., `((()())())`), determine if the tree is "rotatable" based on the symmetry of its leaves.
**Solution:**
*   Implemented a **recursive parser** to convert the string input into a tree object structure.
*   Analyzed sub-trees to compare leaf counts in original vs. reversed order.
*   **Visualization:** Used `matplotlib` to draw the tree dynamically, calculating node positions to ensure a symmetric layout.

### Aufgabe 2: Choreograph (Cycle Optimization)
**Problem:** Find a sequence of moves that returns a dancer to the start position in exactly $m$ steps.
**Solution:**
*   **Step 1 (BFS):** Used Breadth-First Search to identify all "short cycles" (loops that return to start).
*   **Step 2 (DP):** Applied a **Dynamic Programming** approach (similar to the Knapsack Problem) to combine these short cycles to reach the exact target time $m$.

### Aufgabe 3: Nasser Hund (Geometric Pathing)
**Problem:** Calculate the minimum leash length required to walk a path without entering specific polygon areas (lakes).
**Solution:**
*   Modeled the problem using computational geometry.
*   Implemented `point_to_segment` and `segment_to_segment` distance calculations.
*   Iterated over all path segments and lake polygon edges to find the global minimum distance.

### Aufgabe 4: Bibertomograph (Nonogram Solver)
**Problem:** Reconstruct a binary $n \times n$ matrix given row, column, and diagonal sums.
**Solution:**
*   Used **Backtracking (Depth-First Search)** to build the matrix row by row.
*   **Optimization:** Implemented "Look-Ahead Pruning." Before placing a row, the algorithm checks if the remaining empty spots are sufficient to satisfy the column and diagonal constraints.
*   Used **Bitmasks** to efficiently represent and validate row patterns.

### Aufgabe 5: Großstadtbauern (Harvest Scheduling)
**Problem:** Create a 12-month planting schedule (divided into 4 cycles) to maximize the variety of dishes that can be cooked.
**Solution:**
*   modeled the year as 4 cycles of 3 months.
*   Used `itertools.combinations` to generate possible planting sets.
*   Evaluated valid cooking combinations by intersecting available ingredients with required dish ingredients.
*   Optimized the search space to find the configuration yielding the highest "Dish Score."

---

## How to Run

Ensure you have Python installed. If visualization is needed for Task 1, install Matplotlib:
```bash
pip install matplotlib
