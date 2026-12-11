# Shortest Path Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/farah2222/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/farah2222/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 (stdlib only, no network) exact solver for single-source
shortest-path queries on large sparse directed graphs with non-negative
integer edge weights — an entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) ( pot).

## The task

For each query $: the least total weight of a directed path from $
to $, or hBc1$ when $ is unreachable. Exact integers (answers pass ^{53}$);
weights /bin/bash$ to 0^{12}$, including /bin/bashhBcweight edges and cycles, parallel
edges, self-loops, and  = t$ (answer /bin/bash$).

## How it runs

The entry is `main.py` at the repo root. In grading it reads the case from
`/input/<id>.in` and writes answers to `/output/<id>.out` (standard input
is closed there, so the program is file-based; when run locally with no
`/input` case file it falls back to stdin/stdout).

## Method

- **Dijkstra once per distinct query source**, stopping as soon as every
  target of that source is settled; answers shared per (source, target).
- **Flat CSR adjacency** (one pass to count degrees, C-speed prefix sums,
  one pass to fill); edge iteration is two array lookups.
- **One distance array, reset only over the nodes a source reached**
  (touched list) — no O(N) reset per source, which matters on the
  many-sources hidden tests (291–458 sources).
- **Dial's bucket algorithm** when every edge weight is 0, 1 or 2 (the
  many-ties test) instead of the binary heap.
- Fast parse (`map(int, data.split())`), single-write output, exact
  Python integers throughout — no floats anywhere.

## Test results

- All 4 public examples pass byte-for-byte
  (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`).
- 600 random cases cross-checked against an independent Floyd–Warshall
  implementation — all match, including disconnected graphs, zero-weight
  edges and cycles, huge weights (up to  \times 10^{13}$), self-loops,
  single-node graphs, no-edge graphs, chains, and repeated query pairs.
- Stress tests at the hidden-test maxima (25,000 nodes / 60,000 edges /
  50,000 queries) and on chain, fan-out, many-sources and ties shapes all
  run well inside the caps on this VM (practice test ≈ 0.12–0.19 s wall
  including interpreter startup; reference took 0.38 s on the graders'
  practice test).
- Against a reference-style baseline (list-of-lists adjacency, fresh
  `[inf]*N` per source, heapq with early stop) on the same machine, this
  entry is faster on the many-sources, ties and fan-out shapes and within
  ~10% on the chain/random shapes; outputs are byte-identical everywhere.

## Run it locally

```sh
mkdir -p /tmp/sp_in /tmp/sp_out
cp <case>.in /tmp/sp_in/
SP_INPUT_DIR=/tmp/sp_in SP_OUTPUT_DIR=/tmp/sp_out python3.13 main.py
# answers land in /tmp/sp_out/<case>.out
```

## License

MIT — see [LICENSE](LICENSE).
