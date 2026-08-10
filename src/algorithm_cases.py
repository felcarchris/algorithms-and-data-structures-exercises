from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import heapq
import math
import random
import time

import matplotlib.pyplot as plt
import pandas as pd


def scale_relative_runtimes(quicksort_ms: float = 100.0) -> pd.DataFrame:
    relative = {
        "Insertion": 87.0,
        "Selection": 124.0,
        "Shellsort": 1.6,
        "Quicksort": 1.0,
        "Heapsort": 1.6,
    }
    return pd.DataFrame(
        [
            {
                "algorithm": name,
                "relative_index": index,
                "estimated_runtime_ms": round(index * quicksort_ms, 2),
            }
            for name, index in relative.items()
        ]
    ).sort_values("estimated_runtime_ms")


def selection_sort(values: list[int]) -> tuple[list[int], int]:
    items = values.copy()
    steps = 0
    for i in range(len(items)):
        min_index = i
        for j in range(i + 1, len(items)):
            steps += 1
            if items[j] < items[min_index]:
                min_index = j
        if min_index != i:
            items[i], items[min_index] = items[min_index], items[i]
            steps += 1
    return items, steps


def profile_selection_sort(sizes: list[int], seed: int = 42) -> pd.DataFrame:
    rng = random.Random(seed)
    rows: list[dict[str, float | int | str]] = []
    for size in sizes:
        for scenario in ("random", "ascending"):
            values = (
                [rng.randint(1, 1000) for _ in range(size)]
                if scenario == "random"
                else list(range(size))
            )
            start = time.perf_counter()
            _, steps = selection_sort(values)
            elapsed_ms = (time.perf_counter() - start) * 1000
            rows.append(
                {
                    "size": size,
                    "scenario": scenario,
                    "elapsed_ms": round(elapsed_ms, 3),
                    "steps": steps,
                }
            )
    return pd.DataFrame(rows)


def dijkstra_shortest_path(graph: dict[str, dict[str, int]], origin: str, destination: str) -> tuple[list[str], int]:
    distances = {node: math.inf for node in graph}
    previous = {node: None for node in graph}
    distances[origin] = 0
    queue: list[tuple[int, str]] = [(0, origin)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)
        if current_distance > distances[current_node]:
            continue
        if current_node == destination:
            break
        for neighbor, weight in graph[current_node].items():
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = current_node
                heapq.heappush(queue, (candidate, neighbor))

    path = []
    cursor: str | None = destination
    while cursor is not None:
        path.append(cursor)
        cursor = previous[cursor]
    path.reverse()
    return path, int(distances[destination])


@dataclass
class Edge:
    source: str
    target: str
    weight: int


def kruskal_minimum_spanning_tree(nodes: list[str], edges: list[Edge]) -> tuple[list[Edge], int]:
    parent = {node: node for node in nodes}
    rank = {node: 0 for node in nodes}

    def find(node: str) -> str:
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    def union(a: str, b: str) -> None:
        root_a = find(a)
        root_b = find(b)
        if root_a == root_b:
            return
        if rank[root_a] < rank[root_b]:
            parent[root_a] = root_b
        elif rank[root_a] > rank[root_b]:
            parent[root_b] = root_a
        else:
            parent[root_b] = root_a
            rank[root_a] += 1

    mst: list[Edge] = []
    total_weight = 0
    for edge in sorted(edges, key=lambda item: item.weight):
        if find(edge.source) != find(edge.target):
            union(edge.source, edge.target)
            mst.append(edge)
            total_weight += edge.weight
    return mst, total_weight


@dataclass
class DoublyNode:
    value: str
    previous: "DoublyNode | None" = None
    next: "DoublyNode | None" = None


def build_sample_doubly_linked_list() -> DoublyNode:
    first = DoublyNode("Alice")
    second = DoublyNode("Bob", previous=first)
    third = DoublyNode("Charlie", previous=second)
    first.next = second
    second.next = third
    return first


def to_singly_sequence(head: DoublyNode | None) -> list[str]:
    values: list[str] = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def save_runtime_plot(frame: pd.DataFrame, output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    for scenario, subset in frame.groupby("scenario"):
        ax.plot(subset["size"], subset["elapsed_ms"], marker="o", label=scenario)
    ax.set_title("Selection Sort Runtime Profile")
    ax.set_xlabel("Input size")
    ax.set_ylabel("Elapsed time (ms)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path
