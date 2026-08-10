from pathlib import Path

from src.algorithm_cases import (
    Edge,
    build_sample_doubly_linked_list,
    dijkstra_shortest_path,
    kruskal_minimum_spanning_tree,
    profile_selection_sort,
    save_runtime_plot,
    scale_relative_runtimes,
    selection_sort,
    to_singly_sequence,
)


def test_runtime_scaling_and_selection_sort_profile(tmp_path: Path) -> None:
    scaled = scale_relative_runtimes()
    profile = profile_selection_sort([20, 40])
    plot_path = save_runtime_plot(profile, tmp_path / "selection_sort_runtime.png")

    assert not scaled.empty
    assert set(profile["size"]) == {20, 40}
    assert plot_path.exists()
    assert selection_sort([3, 1, 2])[0] == [1, 2, 3]


def test_dijkstra_and_kruskal_cases() -> None:
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    path, cost = dijkstra_shortest_path(graph, "A", "D")
    mst, total_weight = kruskal_minimum_spanning_tree(
        ["A", "B", "C", "D"],
        [
            Edge("A", "B", 1),
            Edge("A", "C", 4),
            Edge("B", "C", 2),
            Edge("B", "D", 5),
            Edge("C", "D", 1),
        ],
    )

    assert path == ["A", "B", "C", "D"]
    assert cost == 4
    assert total_weight == 4
    assert len(mst) == 3


def test_linked_list_conversion() -> None:
    head = build_sample_doubly_linked_list()
    assert to_singly_sequence(head) == ["Alice", "Bob", "Charlie"]
