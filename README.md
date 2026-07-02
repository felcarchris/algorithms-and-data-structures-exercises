# Algorithms and Data Structures Exercises

## Overview
This repository groups short academic exercises about classic algorithms and core data-structure ideas.

## Why this collection exists
- several source files are valuable as study artifacts but too small or incomplete for standalone repositories
- keeping them together makes their educational scope explicit
- the collection creates a cleaner path for later refactoring into reusable implementations

## Current contents
- `Analise de Algoritimos P1` -> preserved as `notebooks/original/algorithms_analysis_p1_original.ipynb`
- `Dijkstra` -> preserved as `notebooks/original/dijkstra_shortest_path_original.ipynb`
- `kruskal` -> preserved as `notebooks/original/kruskal_mst_original.ipynb`
- `lista encadeada` -> preserved as `notebooks/original/linked_list_basics_original.ipynb`

## Positioning
Materials here are presented as academic exercises and concept demonstrations. A notebook or script should move
into a dedicated repository only when it has cleaner structure, reproducible execution and stronger explanation.

## Repository structure
```text
algorithms-and-data-structures-exercises/
|-- README.md
|-- .gitignore
|-- notebooks/
|   `-- original/
|       |-- algorithms_analysis_p1_original.ipynb
|       |-- dijkstra_shortest_path_original.ipynb
|       |-- linked_list_basics_original.ipynb
|       `-- kruskal_mst_original.ipynb
|-- docs/
|   |-- algorithms_analysis_p1_assessment.md
|   |-- dijkstra_shortest_path_assessment.md
|   |-- linked_list_basics_assessment.md
|   `-- kruskal_mst_assessment.md
|-- data/
|   |-- raw/
|   |   `-- .gitkeep
|   `-- processed/
|       `-- .gitkeep
`-- reports/
    `-- .gitkeep
```

## Publishing guidance
- keep notebooks here when they mainly demonstrate a classroom concept or single algorithm
- preserve original wording and notebook structure before any cleanup
- prefer adding short explanatory notes before rewriting the implementation
