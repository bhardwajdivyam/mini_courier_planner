# Mini-Courier Planner
**Design & Analysis of Algorithms — ETCCDA302 | K.R. Mangalam University**

A modular Python prototype that prioritizes parcels, selects a high-value feasible load, computes shortest paths, and constructs an approximate delivery tour.

## Features mapped to the assignment
| Assignment phase | Implementation | Evidence |
|---|---|---|
| 1. Courier Problem Design and Planning | JSON parcel/graph model; integrated pipeline | `report.md`, `data/sample.json` |
| 2. Package Prioritization and Box Filling | Stable merge sort; 0/1 knapsack DP | `algorithms.py`, CLI output |
| 3. Route Maker and Graph Processing | Dijkstra; metric closure; nearest-neighbor TSP heuristic | `algorithms.py`, `planner.py` |
| 4. Performance Testing and Optimization | Repeatable `perf_counter` benchmark | `benchmark.py`, generated CSV/chart |
| 5. Final Report and Demonstration | Documentation, tests, sample run and viva notes | `report.md`, `tests/` |

## Requirements
- Python 3.10 or newer
- No third-party packages are required to run the planner or tests.
- `matplotlib` is optional and only needed to regenerate the chart.

## Run
From this project directory:

```bash
python main.py
python main.py --data data/sample.json
python -m unittest discover -s tests -v
python benchmark.py
```

To generate a chart from benchmark results:
```bash
python plot_benchmark.py
```

## Input format
The JSON file contains:
- `hub`: starting depot node
- `capacity`: maximum parcel weight
- `parcels`: objects with unique `id`, `destination`, positive `weight`, non-negative `priority`, and numeric `deadline`
- `graph`: adjacency-list representation with non-negative edge distances

Distances are undirected in the supplied sample, represented by reciprocal adjacency entries. Dijkstra itself accepts directed graphs.

## Algorithm choices and complexity
- **Merge sort:** O(p log p) time and O(p) auxiliary space for p parcels.
- **0/1 knapsack:** O(pW) time and O(pW) space for p parcels and integer capacity W.
- **Dijkstra with binary heap:** O((V+E) log V) time in the usual sparse-graph bound; O(V+E) storage.
- **Nearest-neighbor tour:** O(V²) with a dense adjacency scan implementation; approximation heuristic, no optimality guarantee.
- **Metric closure:** Dijkstra is run from each required stop; cost depends on number of stops and graph size.

## Important modeling note
The packing objective maximizes the sum of parcel priorities subject to vehicle capacity. It does not include route distance or deadlines as hard constraints. Sorting provides a transparent priority/deadline ordering, while knapsack makes the actual load decision. The route visits each distinct destination of selected parcels once. This is a prototype, not a production logistics optimizer.
