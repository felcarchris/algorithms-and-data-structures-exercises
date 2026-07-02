# Kruskal Minimum Spanning Tree Exercise

## What is preserved
- original notebook copied to `notebooks/original/kruskal_mst_original.ipynb`
- a compact Python exercise explaining Kruskal's algorithm with a `UnionFind` structure
- a second cell that visualizes the graph with `networkx` and `matplotlib`

## Technical assessment
- the notebook is a short didactic exercise, not a production-ready graph library
- the core implementation is conceptually correct for a small weighted graph example
- code duplication appears because `UnionFind` and `kruskal` are reintroduced in separate cells
- visualization helps learning, but execution still depends on a notebook-style environment and inline plotting

## Portfolio decision
This work fits a shared algorithms collection better than a standalone repository. It shows understanding of a
classic minimum spanning tree approach, but its scope is limited to a teaching example.

## Suggested future upgrade path
- extract `UnionFind` and Kruskal logic into reusable Python modules
- add tests covering disconnected graphs, repeated weights and cycle-heavy inputs
- separate the explanatory notebook from the plotting demo for cleaner reuse
