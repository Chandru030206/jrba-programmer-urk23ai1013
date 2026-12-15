# Algorithm Complexity Analysis

| Function | Time Complexity | Space Complexity | One-line Explanation |
| --- | --- | --- | --- |
| `binary_search` | `O(log n)` | `O(1)` | Halves the search interval each iteration using only scalar index variables (`low`, `high`, `mid`). |
| `merge_sort` | `O(n log n)` | `O(n)` | Splits the list across `log n` levels and allocates new merged lists of total size `n` per level. |
| `find_duplicates` | `O(n + d log d)` expected | `O(n)` | Detects duplicates in `O(n)` average time with `set` lookups (`seen`, `duplicates`) and sorts the `d` unique duplicates in `O(d log d)`. |
| `top_k_heaviest` | `O(n + min(k, n) log n)` | `O(n)` | Builds an `n`-element heap in `O(n)` via `heapify` and pops `min(k, n)` heaviest items in `O(log n)` each. |
| `shortest_route` | `O((V + E) log V)` | `O(V + E)` | Uses `heapq`-backed Dijkstra over `V` towns and `E` roads while storing `distances`, `previous`, and heap entries. |
