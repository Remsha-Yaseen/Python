
# Python Graphs & Trees:
------------

## 1. Graphs Overview, Traversals & Representations
* **Graph Types & Uses**: Networks of nodes (vertices) and edges—directed vs. undirected, weighted vs. unweighted, cyclic vs. acyclic (DAG), vertex/edge labeled, and disconnected. Used in maps, networks, recommendations, and dependency resolution.
* **Graph Traversals**:
  * **BFS**: Uses a queue; explores level by level; finds the shortest path in unweighted graphs.
  * **DFS**: Uses a stack or recursion; explores a branch deeply before backtracking; useful for cycle detection and pathfinding.
* **Representations**:
  * **Adjacency List**: Stores neighbor lists per node; space-efficient for sparse graphs and easy to iterate over neighbors.
  * **Adjacency Matrix**: 2D array indexed by nodes; memory-heavy for large graphs, but gives fast edge-existence checks.

## 2. Trees, Tries & Priority Queues
* **Trees & BSTs**: Connected, acyclic graphs. **Binary trees** allow up to two children (left and right); **Binary Search Trees (BST)** keep smaller values on the left and larger values on the right.
* **Tries (Prefix Trees)**: Character-based trees storing shared prefixes once, enabling $O(L)$ search and insertion (where $L$ is string length) for autocomplete and spell checking.
* **Priority Queues**: Serve items by priority rather than strict FIFO queue or LIFO stack order.

## 3. Heaps & Python `heapq`
* **Heap Property**: Tree-based structures maintaining parent-child ordering—**Max-Heap** keeps the largest element at the root (`parent >= children`), while **Min-Heap** keeps the smallest at the root (`parent <= children`).
* **Python `heapq` (Min-Heap)**:
  * Core functions: `heappush()`, `heappop()`, `heappushpop()`, and `heapify()`.
  * **Priority Tuples**: Push `(priority, item)` tuples so the lowest priority number pops first:
    ```python
    import heapq

    my_heap = []
    heapq.heappush(my_heap, (3, "A"))
    heapq.heappush(my_heap, (2, "B"))
    heapq.heappush(my_heap, (1, "C"))
    print(heapq.heappop(my_heap))  # (1, "C")
    ```
