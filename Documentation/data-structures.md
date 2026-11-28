
# Python Data Structures & Algorithms
---------------


## 1. Algorithms, Big O Notation & Problem-Solving
* **Algorithms & Big O**: Finite, unambiguous step-by-step procedures evaluated asymptotically by Big O upper bounds on scaling growth, ignoring constants and lower-order terms.
* **Common Time Complexities**: $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$, $O(2^n)$, and $O(n!)$.
* **Space Complexity**: Tracks memory growth as input size scales, from $O(1)$ constant auxiliary space up to polynomial, exponential, or factorial bounds.
* **Problem-Solving Workflow**: Clarify inputs/outputs, select appropriate data structures and algorithms, draft language-agnostic pseudocode, implement cleanly, test edge cases, and refine.

## 2. Arrays, Stacks & Queues
* **Static vs. Dynamic Arrays**: Static arrays have fixed contiguous size; dynamic arrays (like Python `list`) resize automatically when capacity is reached.
  * *List Complexities*: $O(1)$ index access, $O(1)$ average append / $O(n)$ on resize, and $O(n)$ middle insertion/deletion.
* **Stacks (LIFO)**: Last-In, First-Out structure supporting push and pop operations at the top (typically $O(1)$ time and $O(1)$ auxiliary space on ordinary operations).
* **Queues (FIFO)**: First-In, First-Out structure where items enter at the back (enqueue) and exit from the front (dequeue).

## 3. Singly & Doubly Linked Lists
* **Singly Linked Lists**: Chain of nodes holding `data` and a `next` pointer, traversed forward from `head` to `tail` (`None`).
  * *Time Complexities*: $O(1)$ insert/delete at the beginning; $O(n)$ insert, delete, or search at the end or middle due to traversal.
  * *Auxiliary Space*: $O(1)$ for structural pointer updates (excluding newly allocated nodes).
* **Doubly Linked Lists**: Nodes store `data`, `next`, and `prev` pointers, allowing bidirectional traversal at the cost of extra memory per node.

## 4. Hash Maps, Sets & Collision Resolution
* **ADT vs. Implementation**: An Abstract Data Type (ADT) defines logical operations and behavior, while an implementation defines the underlying mechanics (such as a hash map backing a map ADT with a hash function and array).
* **Dictionaries (Hash Maps) & Sets**:
  * Dictionaries store unique hashable keys mapped to values; sets store unordered, unique hashable elements (use `set()` for an empty set, not `{}`).
  * Average $O(1)$ time for lookup, insertion, and deletion; worst-case $O(n)$ when collisions degrade buckets.
* **Hash Collisions**: Occur when distinct keys hash to the same value or map to the same array index, resolved via **chaining** (linked lists/buckets per slot) or **open addressing** (probing for the next open slot).
* **Selection Rules of Thumb**: Use lists for indexed sequences, stacks for LIFO/undo/backtracking, queues for FIFO/BFS, linked lists for frequent front updates without random access, hash maps for key-value lookups/caching, and sets for uniqueness and set operations.
