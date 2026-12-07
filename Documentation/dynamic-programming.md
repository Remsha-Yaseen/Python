# Python Dynamic Programming:
------------


## 1. Core Principles & Climbing Stairs
* **Dynamic Programming**: Solves complex problems by breaking them into simpler subproblems and storing results to avoid redundant computation.
* **Overlapping Subproblems**: Repeated occurrences of identical subproblems are cached instead of recomputed; **Optimal Substructure** means optimal subproblem solutions combine to form an optimal overall solution.
* **Climbing Stairs (Ways for 1 or 2 steps)**:
  * *Naive Recursion*: Recalculates shared subproblems repeatedly—$O(2^n)$ upper-bound time and $O(n)$ call-stack space.
  * *Memoization (Top-Down)*: Caches recursive results in a dictionary (`memo`); $O(n)$ time and $O(n)$ space (cache + call stack).
  * *Tabulation (Bottom-Up)*: Iteratively fills a `dp` list from base cases upward without recursion; $O(n)$ time and $O(n)$ space.
  * *Constant-Space Optimization*: Tracks only the previous two states (`prev2`, `prev1`) when each transition depends only on two prior values—$O(n)$ time and $O(1)$ auxiliary space.

## 2. Coin Change Problem (Tabulation)
* **Algorithm**: Initialize `dp = [float('inf')] * (amount + 1)` with `dp[0] = 0`. For each `i` from `1` to `amount` and each `coin <= i`, update `dp[i] = min(dp[i], dp[i - coin] + 1)`. Return `dp[amount]` if reachable, else `-1`:


  ```python
  def min_coins(amount, coins):
      dp = [float('inf')] * (amount + 1)
      dp[0] = 0
      for i in range(1, amount + 1):
          for coin in coins:
              if coin <= i:
                  dp[i] = min(dp[i], dp[i - coin] + 1)
      return dp[amount] if dp[amount] != float('inf') else -1
  ```python



* Complexity: $O(\text{amount} \times \text{number\_of\_coins})$ time and $O(\text{amount})$ auxiliary space.



## 3. Applications & When to Use DP

* Real-World Applications: GPS route optimization, spell checkers/autocomplete (edit distance), financial modeling/portfolio optimization, and resource allocation (knapsack variants).

* Selection Criteria: Overlapping subproblems, optimal substructure, repeated work in naive recursion, and trading extra space for faster time complexity.
