
# Python Recursion:
--------

## 1. Core Concepts & Anatomy
* **Recursion**: A technique where a function calls itself on a progressively smaller subproblem until reaching a stopping condition.
* **Base Case**: The termination condition that stops further recursive calls; omitting or misdefining it causes infinite recursion and a `RecursionError`.
* **Recursive Case**: The self-call with updated arguments that advance toward the base case (e.g., `number - 1`).

## 2. Execution Order & The Call Stack
* **Call Stack (LIFO)**: Python tracks active function calls in stack frames (holding arguments and local variables) pushed onto a Last-In, First-Out stack.
* **Pre-Call vs. Post-Call Code**:
  * Statements *before* the recursive call execute as calls descend down the stack.
  * Statements *after* the recursive call execute as paused frames resume and unwind in LIFO order when the base case returns.

## 3. Building Results & Use Cases
* **Building Data Recursively**: Return values from deeper calls bubble back up to callers, which extend or combine them (such as appending to a list returned from a smaller subproblem).
* **Practical Applications**: Suitable for sequential tasks (countdowns, count-ups, list generation) and hierarchical or variable-depth structures such as directory/file trees.
