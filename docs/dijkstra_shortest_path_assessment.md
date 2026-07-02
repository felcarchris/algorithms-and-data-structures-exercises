# Dijkstra Shortest Path Exercise

## What is preserved
- original notebook copied to `notebooks/original/dijkstra_shortest_path_original.ipynb`
- a Python example implementing Dijkstra's algorithm over a small weighted graph
- a simple `networkx` visualization of the graph structure

## Technical assessment
- the notebook is primarily a learning exercise, not a polished implementation package
- the main Dijkstra function communicates the core idea clearly for a toy example
- one opening code cell is unrelated to the shortest-path topic, which shows the notebook still carries exploratory residue
- path reconstruction is handwritten inside the notebook and would benefit from clearer graph abstractions and tests

## Portfolio decision
This notebook belongs in the shared algorithms collection. It demonstrates a classic shortest-path concept well
enough for academic evidence, but not with the completeness or cleanliness expected from a standalone repository.

## Suggested future upgrade path
- remove unrelated exploratory cells and tighten the notebook narrative
- implement an explicit graph class or adjacency helper instead of raw dictionaries only
- add tests for unreachable nodes and multiple-path scenarios
