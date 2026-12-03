
# Python Searching & Sorting Algorithms:
-----------

## 1. Searching Algorithms
* **Linear Search**: Checks items sequentially from start to finish; returns the target index or `-1` if absent.
  * *Python `-1` Caveat*: Because `-1` indexes the last element of a non-empty list in Python, always verify the result is not `-1` before indexing.
  * *Complexity*: Time $O(n)$, Space $O(1)$. Works on unsorted lists; best for small or unsorted collections.
* **Binary Search**: Repeatedly halves a **sorted** (ascending) search space using `low = 0`, `high = len(arr) - 1`, `while low <= high`, and `mid = (low + high) // 2`.
  * *Boundary Updates*: Move `low = mid + 1` when `arr[mid] < target`; move `high = mid - 1` when `arr[mid] > target`.
  * *Variations & Complexity*: Standard search runs in $O(\log n)$ time and $O(1)$ space (returning index or `-1`). Recording visited midpoints in `path_to_target` (returning path + status/index or empty list + `"Value not found"`) uses $O(\log n)$ auxiliary space.

## 2. Divide-and-Conquer & Merge Sort
* **Divide-and-Conquer**: Breaks a problem into smaller subproblems—typically via recursion—solves them, and combines results.
* **Merge Sort**:
  * *Base Case & Splitting*: Stops when `len(array) <= 1`; splits into halves and recursively sorts each.
  * *Merging*: Compares front elements of both sorted halves, writes the smaller value, advances pointers, and flushes remaining elements. Even when writing merged elements back into the original list via `sorted_index`, sliced halves mean it is not in-place.
  * *Complexity*: Time $O(n \log n)$ ($\log n$ split levels times $O(n)$ merge work per level), Space $O(n)$.

