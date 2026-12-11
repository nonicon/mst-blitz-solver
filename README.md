# MST Blitz Solver

[![MST Blitz Solver](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nonicon/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nonicon/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## The task

Read one undirected weighted graph from `/input/<id>.in` and write the total weight of its minimum spanning tree to `/output/<id>.out`, or `-1` when the graph is not connected. Up to 50,000 vertices and 100,000 edges, weights from 0 to 2^62 − 1, answers past 2^63 — all handled with exact integers.

## How it works

Kruskal's algorithm with an iterative union-find (path halving + union by size), tuned for speed:

- **Fast parsing** — the input is read as bytes and converted with the C-level `bytes.split` + `map(int)` pair.
- **Packed edges** — each edge is packed into a single integer, `(w << 32) | (u << 16) | v`, so the edge list sorts by weight with the C integer sort (vertices fit in 16 bits) and unpacks with three cheap bit operations in the scan loop.
- **Early exits** — a single vertex always answers `0`, and fewer than `n − 1` edges can never connect `n` vertices, so those cases skip the full parse entirely.
- **Exact arithmetic** — weights and totals are plain Python integers; no floating point anywhere, so giant weights and totals past 2^63 stay exact.

Standard library only; no third-party packages, no network.

## Run it

```sh
python3 -P -s main.py
```

It reads the single `.in` file in `/input` and writes `<id>.out` to `/output`.

## Verification

- All 7 public examples from the kit pass, including the practice test (17,600 vertices, 50,600 edges) in ~111 ms wall time including interpreter start.
- 6 generated hidden-test-shaped graphs (dense, many repeated weights, long chain, star, disconnected, zeros and giants) match an independent Prim's-algorithm reference exactly, in ~120–160 ms wall time each.
- 9 edge cases pass: loops, all-zero weights, maximum weights, duplicate edges, isolated vertices, and answers past 2^63.

## License

MIT — see [LICENSE](LICENSE).
