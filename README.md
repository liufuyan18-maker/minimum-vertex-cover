# minimum-vertex-cover

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/liufuyan18-maker/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/liufuyan18-maker/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Entry for the Make.fun bounty "Minimum Vertex Cover: Fast Exact Graph Kernel":
https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

`main.py` (Python 3, standard library only) reads a batch of up to 64
undirected graphs (each at most 40 vertices) from the single file in
`/input` and writes the exact minimum vertex cover size of each graph,
one integer per line, to `/output/<id>.out`.

Method: bitmask adjacency, kernelization reductions (isolated vertices
dropped, a degree-1 vertex forces its neighbour into the cover), a
greedy maximal-matching lower bound, a greedy maximum-degree upper
bound, and branch-and-bound on a maximum-degree vertex (it is in the
cover, or all of its neighbours are).

Run locally: `python3 main.py < sample.txt`
