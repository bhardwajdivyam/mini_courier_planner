"""Core algorithms for the Mini-Courier Planner."""

from __future__ import annotations
from typing import Any


def merge_sort_parcels(parcels: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return parcels sorted by priority (descending), then deadline (ascending).

    Merge sort is stable and has O(n log n) time and O(n) auxiliary space.
    """
    def key(p: dict[str, Any]):
        return (-int(p["priority"]), int(p["deadline"]))

    def sort(items):
        if len(items) <= 1:
            return items[:]
        mid = len(items) // 2
        left, right = sort(items[:mid]), sort(items[mid:])
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if key(left[i]) <= key(right[j]):
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
        merged.extend(left[i:]); merged.extend(right[j:])
        return merged

    return sort(parcels)


def knapsack_01(parcels: list[dict[str, Any]], capacity: int):
    """Solve 0/1 knapsack; maximize priority value under weight capacity.

    Returns (selected parcels, total value, total weight, DP table).
    """
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    if any(int(p["weight"]) <= 0 for p in parcels):
        raise ValueError("Every parcel must have a positive weight.")

    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, start=1):
        weight, value = int(parcel["weight"]), int(parcel["priority"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weight <= cap:
                dp[i][cap] = max(dp[i][cap], value + dp[i - 1][cap - weight])

    selected, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            cap -= int(parcel["weight"])
    selected.reverse()
    total_weight = sum(int(p["weight"]) for p in selected)
    return selected, dp[n][capacity], total_weight, dp


def dijkstra(graph: dict[str, dict[str, float]], source: str):
    """Compute shortest distances and predecessors using a min-heap."""
    import heapq
    if source not in graph:
        raise KeyError(f"Unknown source node: {source}")
    for node, neighbors in graph.items():
        for neighbor, weight in neighbors.items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights.")
            if neighbor not in graph:
                raise ValueError(f"Neighbor {neighbor!r} is missing from graph.")
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(heap, (candidate, neighbor))
    return distances, previous


def reconstruct_path(previous: dict[str, str | None], target: str):
    """Reconstruct a path from a Dijkstra predecessor map."""
    if target not in previous:
        raise KeyError(f"Unknown target node: {target}")
    path, node = [], target
    while node is not None:
        path.append(node)
        node = previous[node]
    return list(reversed(path))


def nearest_neighbor_tour(graph: dict[str, dict[str, float]], start: str):
    """Build a TSP-style approximate tour using nearest unvisited neighbor.

    The graph is expected to be connected for a complete delivery tour.
    Returns (tour, total distance). The start node is repeated at the end
    when a return edge exists.
    """
    if start not in graph:
        raise KeyError(f"Unknown start node: {start}")
    unvisited = set(graph) - {start}
    tour, current, total = [start], start, 0.0
    while unvisited:
        candidates = [(weight, node) for node, weight in graph[current].items()
                      if node in unvisited]
        if not candidates:
            raise ValueError(f"No reachable unvisited neighbor from {current}.")
        weight, nxt = min(candidates)
        total += weight
        tour.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    if start in graph[current]:
        total += graph[current][start]
        tour.append(start)
    return tour, total
