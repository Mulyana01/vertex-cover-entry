# Minimum Vertex Cover Solver

Entry for the make.fun bounty **[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)**.

[![Bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Mulyana01/vertex-cover-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Mulyana01/vertex-cover-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

## How it works

A single Python program (`main.py`, standard library only) that prints the
exact minimum vertex cover size for each graph in a batch. It reads
`/input/<id>.in` (first line `T`, then per graph `N M` and `M` edge lines,
`N <= 40`) and writes one integer per line to `/output/<id>.out`.

Exact kernel + branch-and-bound over bitmask adjacency:

- Reductions first: isolated vertices drop out, and a leaf's parent is
  always taken into the cover.
- Disconnected graphs split into components that are solved separately.
- Branching picks the maximum-degree vertex: either it joins the cover, or
  all of its neighbours do. A maximal-matching lower bound and a greedy
  upper bound prune the search.

Validated against brute force on hundreds of random small graphs and timed
on random 40-vertex graphs.

## Run

```sh
mkdir -p out
MAKEFUN_INPUT_DIR=<input-dir> MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Without the environment variables it uses `/input` and `/output`, as the
bounty harness does.

## License

MIT — see [LICENSE](LICENSE).
