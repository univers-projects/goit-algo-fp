# Algorithms and Data Structures

## Task 1: Singly Linked List

A singly linked list is a linear data structure where each node stores a value and a reference to the next node. Unlike arrays, linked lists do not require contiguous memory and allow dynamic insertions and deletions.

### Implemented features:

* **Reverse** the list by re-linking node pointers.
* **Sort** the list using Merge Sort.
* **Merge** two sorted linked lists into one.

### Run:

```bash
  python singly_linked_list.py
```

This will show:

* The original list
* Reversed list
* Sorted list
* Merged sorted list

---

## Task 2: Pythagoras Tree (Recursion & Fractals)

A Pythagoras Tree is a fractal built by recursively placing two squares on top of a parent square, rotated at angles. This produces a branching tree-like pattern.

### Implemented features:

* Recursive drawing of the fractal.
* Gradient coloring from trunk (brown) to leaves (green).
* User-controlled recursion depth.

### Run:

```bash
  python pythagoras_tree.py --level 9 --size 120 --angle 0
```

#### Parameters:

* `--level` : recursion depth (e.g., 6, 9, 12)
* `--size`  : base square size in pixels (default 120)
* `--angle` : rotation of the trunk (default 0)

Example:

```bash
    python pythagoras_tree.py --level 11
    python pythagoras_tree.py --level 8 --size 160
```

---

## Task 3: Dijkstra's Algorithm with Binary Heap

Dijkstra’s algorithm finds the shortest paths from a starting vertex to all other vertices in a weighted graph. It requires non-negative edge weights. To optimize vertex selection, a binary heap (priority queue) is used.

### Implemented features:

* Graph representation with adjacency lists.
* Shortest path computation using Dijkstra’s algorithm.
* Binary heap (`heapq`) for efficient vertex selection.
* Path reconstruction from source to target.

### Run:

```bash
    python dijkstra_heap.py
```

This will display shortest distances and example paths from the source vertex.

---

## Task 4: Binary Heap Visualization

A binary heap can be represented as an array, where children of node `i` are at indices `2*i+1` and `2*i+2`. To visualize the heap as a tree, the array is converted into a binary tree structure and drawn using `networkx` and `matplotlib`.

### Implemented features:

* Convert an array-based heap into a binary tree.
* Visualize the tree structure using `networkx`.
* Supports missing nodes with `None` values.

### Run:

```bash
    python binary_heap_visualization.py
```

This will open a window showing the tree structure of the heap.

---

## Task 5: Binary Tree Traversal Visualization (DFS & BFS)

Visualizes depth-first (stack) and breadth-first (queue) traversals on a binary tree. Each visited node receives a unique hex RGB color that transitions from dark to light according to the visit order.

### Implemented features:

* Non-recursive DFS (stack) and BFS (queue).
* Step-by-step animation using NetworkX + Matplotlib.
* Color gradient (#RRGGBB) by traversal sequence.

### Run:

```bash
    python tree_traversal_visualization.py
```

Set `mode = "dfs"` or `"bfs"` in `__main__` (or expose as CLI flags if desired).

---

## Task 6: Greedy vs Dynamic Programming (Max Calories under Budget)

Choose food items to maximize total calories without exceeding a budget.
Includes a fast greedy ratio method and an optimal 0/1 knapsack DP.

### Run:

```bash
    python food_selection.py
```

---

## Task 7: Monte Carlo – Two Dice Sums

Simulate many throws of two fair dice, estimate probabilities of sums (2–12), and compare with analytical values (1/36..6/36..1/36).

### Run:

```bash
    python dice_monte_carlo.py --trials 100000 --plot
    python dice_monte_carlo.py --trials 1000000 --seed 42
```

The script prints a probability table and (optionally) shows a comparison chart. Larger trial counts converge to the analytic distribution (peak at 7 ≈ 16.67%).

### Conclusions

* The Monte Carlo estimates closely match the analytical probabilities (1/36..6/36..1/36), with the peak at sum = 7 (~16.67%).
* As the number of trials increases, the absolute error decreases. With 100k–1M trials, deviations are typically a few tenths of a percentage point.
* The simulated distribution is symmetric around 7, and extreme sums (2 and 12) occur least often.
* Results are reproducible when a random seed is set; differences without a seed are due to sampling variability.
