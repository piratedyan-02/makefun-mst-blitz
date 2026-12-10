[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/piratedyan-02/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/piratedyan-02/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

Entry for the make.fun bounty **"Minimum Spanning Tree Blitz: Fastest Solver Wins"**
($2, https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa),
by @piratedyan-02.

A standard-library-only Python 3.13 program that reads one graph from stdin
(first line `N M`, then `M` lines `u v w` for an undirected edge between
0-based vertices `u` and `v` of integer weight `w`) and prints one integer:
the exact total weight of the minimum spanning tree, or `-1` when the graph
is not connected.

Method: Kruskal's algorithm — sort edges by weight (C-speed tuple sort),
union-find with path compression and union by size, stopping as soon as
`N-1` edges are taken. Single vertex: `0`.

Verified against a brute-force O(N^2) Prim implementation on 300+ random
graphs (sparse, dense, equal weights, negative weights, disconnected,
self-loops, duplicate edges) plus edge cases: 0 mismatches. Deterministic
across runs. 20,000 vertices / 200,000 edges solves in ~0.56 s.

## Run

```sh
printf '4 4\n0 1 1\n1 2 2\n0 2 5\n2 3 1\n' | python3 main.py
# 4
```
