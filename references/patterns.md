# Patterns

Match clues to a technique, then check "Fails when" before suggesting it. Clues
are hints, not proof. Costs are typical; confirm them for the actual solution.

## Arrays and strings

| Clue | Technique | Typical cost | Fails when |
| --- | --- | --- | --- |
| "Have I seen it?", pairs, counts | Hash map or set | O(n) time and space | Order or ranges matter |
| Sorted input, find a pair | Two pointers | O(n), O(1) space | Unsorted, and original order must stay |
| Longest or shortest contiguous run | Sliding window | O(n) | Growing or shrinking has no steady effect, such as sums with negatives |
| Subarray sum equals k, negatives allowed | Prefix sum + hash map | O(n) time and space | Values change between queries |
| Many range sums, no updates | Prefix sum | O(n) build, O(1) query | Updates, or min/max |
| Sorted, or "smallest x that works" | Binary search | O(log n) checks | The yes/no answer flips more than once |
| Next greater or smaller element | Monotonic stack | O(n) | You need the k-th greater element |
| Max or min of each window | Monotonic deque | O(n) | You need the median |
| Overlapping ranges | Sort intervals, then sweep | O(n log n) | Intervals arrive live |

## Lists, trees and heaps

| Clue | Technique | Typical cost | Fails when |
| --- | --- | --- | --- |
| Cycle or middle of a linked list | Fast and slow pointers | O(n), O(1) space | You need random access |
| Top k, k-th largest, merge k lists | Heap | O(n log k) | You need everything sorted |
| Answer built from subtrees | Tree DFS | O(n) | Depth exceeds the recursion limit |
| Level by level | Tree BFS | O(n) | Memory is tight on wide trees |
| Many words, shared prefixes | Trie | O(length) per lookup | Only whole-word lookups; use a set |

## Graphs

| Clue | Technique | Typical cost | Fails when |
| --- | --- | --- | --- |
| Fewest steps, equal costs | BFS | O(V + E) | Edges have different weights |
| Regions, reachability | DFS or BFS | O(V + E) | You need weighted distance |
| Prerequisites, ordering | Topological sort | O(V + E) | The graph has a cycle (detect it) |
| Groups that merge over time | Union-find | Near O(1) per operation | Edges are removed |
| Cheapest path, weights >= 0 | Dijkstra | O((V + E) log V) | Any negative edge; use Bellman-Ford |

## Search and optimization

| Clue | Technique | Typical cost | Fails when |
| --- | --- | --- | --- |
| List every combination, small n | Backtracking | Exponential | You only need a count or a best value |
| Best or count, overlapping subproblems | Dynamic programming | States x work per state | The state misses something the future needs |
| A local choice is provably safe | Greedy | Often O(n log n) | A counterexample exists; try small ones |

## Advanced

| Clue | Technique | Typical cost | Fails when |
| --- | --- | --- | --- |
| Find a pattern in a long text | KMP | O(n + m) | Fuzzy or many-pattern matching |
| Range queries with updates | Segment tree | O(log n) per operation | Overkill without updates |
| Range min/max, no updates | Sparse table | O(n log n) build, O(1) query | Any update; sums need prefix sums |

## Easily confused

- **Window or prefix sum?** With a sum target and negative numbers, use a
  prefix sum with a map.
- **BFS or Dijkstra?** Equal edge costs need only BFS.
- **Greedy or DP?** Look for a counterexample to greedy first.
- **Prefix sum, sparse table or segment tree?** Static sums, static min/max,
  and changing data, in that order.
- **Heap or sort?** For a small k or live data, use a heap. For a one-off,
  sorting is often simpler.

## Reading constraints

Rough guides for a typical time limit:

| n up to | Often fine |
| --- | --- |
| 20 | O(2^n) |
| 500 | O(n^3) |
| 5,000 | O(n^2) |
| 100,000 | O(n log n) |
| 1,000,000 | O(n) |
