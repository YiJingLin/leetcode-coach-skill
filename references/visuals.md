# Visuals

One style per pattern. Swap in the user's example, use 3-4 frames, and keep
every line under 35 characters. Ask them to predict the last frame.

## Hash map

```
nums = [2, 7, 11]  target = 9
at 2: need 7  seen {}     store 2
at 7: need 2  seen {2:0}  found!
```

## Two pointers

```
target = 9
[1, 3, 4, 6, 8]
 L           R   1+8=9  found
target = 10
 L           R   1+8=9  low, L++
    L        R   3+8=11 high, R--
    L     R      3+6=9  low, L++
       L  R      4+6=10 found
```

## Sliding window

```
longest run without repeats
[a b] c b   len 2
[a b c] b   len 3
 a b [c b]  b repeats: shrink
```

## Prefix sum

```
nums      3  -1   4
prefix 0  3   2   6
sum of last two = 6 - 3 = 3
```

## Binary search

```
find 7
[1  3  5  7  9]
 L     M     R   5 < 7, go right
          L  R   M = L = 7, found
```

## Monotonic stack

```
next greater in [2, 1, 3]
see 2  stack [2]
see 1  stack [2, 1]
see 3  pops 1, 2: both get 3
```

## Monotonic deque

```
max of each 2 in [1, 3, 2]
see 1  deque [1]
see 3  drop 1  deque [3]  max 3
see 2  deque [3, 2]       max 3
```

## Intervals

```
1--3
  2----5
        6--8
merged: 1-5, 6-8
```

## Fast and slow pointers

```
1 -> 2 -> 3 -> 4 -> 5
S,F
     S    F
          S         F   S = middle
```

## Heap

```
top 2 of [5, 1, 9, 6]
add 5, 1   heap {1, 5}
see 9      drop 1  {5, 9}
see 6      drop 5  {6, 9}
```

## Tree DFS and BFS

```
      1
     / \
    2   3
   / \
  4   5
DFS (preorder): 1 2 4 5 3
BFS (levels):   1 | 2 3 | 4 5
```

## Trie

```
words: car, cat
c - a - r*
      \ t*      * = word ends
```

## Graph BFS

```
S . .     0 1 2
. # .  -> 1 # 3
. . .     2 3 4
number = steps from S
```

## Topological sort

```
A -> C, B -> C, C -> D
ready [A, B]  take A
ready [B]     take B, frees C
ready [C]     take C, frees D
```

## Union-find

```
start     {1} {2} {3} {4}
join 1,2  {1 2} {3} {4}
join 3,4  {1 2} {3 4}
join 2,3  {1 2 3 4}
```

## Dijkstra

```
A-B 1, B-C 2, A-C 5
        A  B  C
start   0  -  -
take A  0  1  5
take B  0  1  3   3 beats 5
```

## Backtracking

```
subsets of [1, 2]
[]
+- [1]
|  +- [1, 2]
+- [2]
```

## Dynamic programming

```
climb stairs, 1 or 2 at a time
step   0  1  2  3  4
ways   1  1  2  3  5
               2+3 = 5
```

## Greedy

```
most meetings: earliest end first
1-3  take
2-5  skip, overlaps
4-6  take
```

## KMP

```
pattern  a b a b c
lps      0 0 1 2 0
fail at c: keep "ab", go on at 2
```

## Segment tree

```
sum of [2, 1, 4, 3]
         10
       /    \
      3      7
     / \    / \
    2   1  4   3
```

## Sparse table

```
min of [4, 2, 5, 1]
len 1   4  2  5  1
len 2   2  2  1
len 4   1
min(0..2) = min(2, 2) = 2
```
