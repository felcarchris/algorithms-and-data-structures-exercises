from __future__ import annotations

import json
from pathlib import Path
import textwrap


PROJECT_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = PROJECT_ROOT / "notebooks"


def markdown_cell(cell_id: str, source: str) -> dict:
    return {"cell_type": "markdown", "id": cell_id, "metadata": {}, "source": [line + "\n" for line in textwrap.dedent(source).strip("\n").splitlines()]}


def code_cell(cell_id: str, source: str) -> dict:
    return {"cell_type": "code", "id": cell_id, "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in textwrap.dedent(source).strip("\n").splitlines()]}


def write_notebook(path: Path, cells: list[dict]) -> None:
    notebook = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.10"}}, "nbformat": 4, "nbformat_minor": 5}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(notebook, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


setup = """
from pathlib import Path
import sys

PROJECT_ROOT = Path.cwd().resolve()
if PROJECT_ROOT.name == "notebooks":
    PROJECT_ROOT = PROJECT_ROOT.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
"""


write_notebook(
    NOTEBOOK_DIR / "algorithm_analysis_case_study.ipynb",
    [
        markdown_cell("intro", "# Algorithm Analysis Case Study\n\nEste notebook reconstrói o exercício original sobre tempos relativos e seleção por uma ótica mais verificável e organizada."),
        code_cell("setup", setup),
        code_cell("imports", "from src.algorithm_cases import profile_selection_sort, save_runtime_plot, scale_relative_runtimes"),
        code_cell("runtime-scale", "scaled = scale_relative_runtimes(quicksort_ms=100)\ndisplay(scaled)"),
        code_cell("selection-profile", "profile = profile_selection_sort([20, 40])\nplot_path = save_runtime_plot(profile, FIGURES_DIR / 'selection_sort_runtime.png')\ndisplay(profile)\nplot_path"),
    ],
)

write_notebook(
    NOTEBOOK_DIR / "dijkstra_shortest_path_case_study.ipynb",
    [
        markdown_cell("intro", "# Dijkstra Shortest Path Case Study\n\nA implementação abaixo transforma o exercício original em um exemplo local, determinístico e fácil de revisar."),
        code_cell("setup", setup),
        code_cell("imports", "from src.algorithm_cases import dijkstra_shortest_path"),
        code_cell("run", "graph = {'A': {'B': 1, 'C': 4}, 'B': {'A': 1, 'C': 2, 'D': 5}, 'C': {'A': 4, 'B': 2, 'D': 1}, 'D': {'B': 5, 'C': 1}}\npath, cost = dijkstra_shortest_path(graph, 'A', 'D')\nprint({'path': path, 'cost': cost})"),
    ],
)

write_notebook(
    NOTEBOOK_DIR / "kruskal_mst_case_study.ipynb",
    [
        markdown_cell("intro", "# Kruskal MST Case Study\n\nEste caso de estudo reconstrói o algoritmo de Kruskal com união-busca e um exemplo pequeno de árvore geradora mínima."),
        code_cell("setup", setup),
        code_cell("imports", "from src.algorithm_cases import Edge, kruskal_minimum_spanning_tree"),
        code_cell("run", "edges = [Edge('A', 'B', 1), Edge('A', 'C', 4), Edge('B', 'C', 2), Edge('B', 'D', 5), Edge('C', 'D', 1)]\nmst, total_weight = kruskal_minimum_spanning_tree(['A', 'B', 'C', 'D'], edges)\nprint({'total_weight': total_weight, 'edges': [(edge.source, edge.target, edge.weight) for edge in mst]})"),
    ],
)

write_notebook(
    NOTEBOOK_DIR / "linked_list_basics_case_study.ipynb",
    [
        markdown_cell("intro", "# Linked List Basics Case Study\n\nA ideia do notebook original foi preservada, mas agora a estrutura de dados e a conversão são apresentadas de forma mais clara."),
        code_cell("setup", setup),
        code_cell("imports", "from src.algorithm_cases import build_sample_doubly_linked_list, to_singly_sequence"),
        code_cell("run", "head = build_sample_doubly_linked_list()\nsequence = to_singly_sequence(head)\nprint(sequence)"),
    ],
)
