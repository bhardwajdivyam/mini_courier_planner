"""Repeatable runtime benchmark for the major algorithmic components."""

import csv
import random
import time
from algorithms import merge_sort_parcels, knapsack_01, dijkstra, nearest_neighbor_tour


def timed(callable_, repeats=3):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        callable_()
        samples.append(time.perf_counter() - start)
    return sum(samples) / len(samples)


def make_parcels(n, seed=42):
    rng = random.Random(seed)
    return [{"id": f"P{i}", "weight": rng.randint(1, 10),
             "priority": rng.randint(1, 100), "deadline": rng.randint(1, 30),
             "destination": f"N{i}"} for i in range(n)]


def make_graph(n, seed=42):
    rng = random.Random(seed)
    # Complete undirected graph ensures nearest-neighbor can always select
    # an unvisited node and return to the depot.
    graph = {f"N{i}": {} for i in range(n)}
    for i in range(n):
        for j in range(i + 1, n):
            w = rng.randint(1, 30)
            graph[f"N{i}"][f"N{j}"] = w
            graph[f"N{j}"][f"N{i}"] = w
    return graph


def run_benchmarks(sizes=(20, 50, 100, 200), output="benchmark_results.csv"):
    rows = []
    for n in sizes:
        parcels = make_parcels(n)
        graph = make_graph(n)
        rows.append({
            "n": n,
            "merge_sort_seconds": timed(lambda: merge_sort_parcels(parcels)),
            "knapsack_seconds": timed(lambda: knapsack_01(parcels, 100)),
            "dijkstra_seconds": timed(lambda: dijkstra(graph, "N0")),
            "nearest_neighbor_seconds": timed(lambda: nearest_neighbor_tour(graph, "N0")),
        })
    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return rows


if __name__ == "__main__":
    results = run_benchmarks()
    print("Average wall-clock runtime (seconds; 3 repetitions):")
    for row in results:
        print(row)
