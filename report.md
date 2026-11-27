# Capstone Report: Mini-Courier Planner

**Course:** Design & Analysis of Algorithms (ETCCDA302)  
**Programme:** B.Tech CSE & Specializations  
**Faculty:** Dr. Shweta Agarwal  
**Student Name:** Divyam Bhardwaj 
**Roll No.:** 2501010202

## Abstract
Mini-Courier Planner integrates sorting, dynamic programming and graph algorithms into a small delivery-planning application. It orders parcels by priority and deadline, selects a feasible high-value subset under a vehicle capacity, computes shortest paths between delivery locations, and approximates a tour using the nearest-neighbor heuristic.

## Phase 1 — Courier Problem Design and Planning
### Problem formulation
A courier depot must decide which parcels to load into a vehicle and in what order to visit the selected delivery locations. Each parcel has an identifier, destination, weight, priority value and deadline rank/time. The road network is a weighted graph: vertices represent the depot/customer locations and non-negative edge weights represent distance in kilometres.

### Data structures
- Parcel: dictionary/object with `id`, `destination`, `weight`, `priority`, `deadline`.
- Road network: adjacency dictionary `graph[u][v] = distance`.
- DP table: `dp[i][c]` stores the maximum value obtainable from the first i parcels with capacity c.
- Shortest-path predecessor map: supports reconstructing actual paths.

### Integrated workflow
1. Validate the dataset and references.
2. Sort parcels by descending priority, then ascending deadline.
3. Run 0/1 knapsack to maximize total priority within capacity.
4. Collect distinct destinations from selected parcels.
5. Run Dijkstra from each required stop and form a shortest-path metric closure.
6. Apply nearest-neighbor from the hub to generate a feasible approximate tour.

## Phase 2 — Package Prioritization and Box Filling
Merge sort provides O(p log p) ordering. The tie-breaker is earliest deadline. The 0/1 knapsack recurrence is:

`DP[i][c] = max(DP[i-1][c], value_i + DP[i-1][c-weight_i])`

when `weight_i <= c`; otherwise the previous row is copied. Each parcel is either selected once or not selected. The selected load is reconstructed by tracing the DP table backwards.

The objective is total priority, not parcel count. A lower-weight combination can therefore be preferred if it yields a larger total priority.

## Phase 3 — Route Maker and Graph Processing
Dijkstra computes shortest distances from a source in a graph with non-negative weights. The predecessor map reconstructs the path. For multiple delivery points, the application computes shortest distances between every pair of required stops, then applies nearest-neighbor: repeatedly choose the closest unvisited stop. This is a TSP approximation and may not produce the globally shortest tour.

## Phase 4 — Performance Testing and Optimization
Run `python benchmark.py` to generate `benchmark_results.csv`. Each timing is the mean of three `time.perf_counter()` measurements. The benchmark uses deterministic synthetic inputs at sizes 20, 50, 100 and 200. Results are machine- and load-dependent; the generated CSV is the measured evidence for the machine on which the script is run. Do not copy timings from another machine as if they were yours.

### Complexity analysis
| Component | Time complexity | Space complexity |
|---|---:|---:|
| Merge sort | O(p log p) | O(p) |
| 0/1 knapsack | O(pW) | O(pW) |
| Dijkstra (binary heap) | O((V+E) log V) | O(V+E) |
| Nearest neighbor | O(V²) | O(V) additional |
| Metric closure | O(k(V+E) log V) | O(k² + V + E) approximately |

Here p is parcel count, W is integer vehicle capacity, V/E are graph vertices/edges, and k is number of required stops.

### Potential improvements
- Use a one-dimensional knapsack DP to reduce DP storage to O(W), while iterating capacities downward.
- Use A* when suitable admissible geographic heuristics are available.
- Improve the tour using 2-opt local search or compare against exact TSP on tiny instances.
- Add time windows, service durations, multiple vehicles and route/packing joint optimization.
- Use profiling and larger representative datasets before optimizing bottlenecks.

## Phase 5 — Final Report and Demonstration
### Expected execution evidence
1. Terminal output from `python main.py`.
2. Passing test output from `python -m unittest discover -s tests -v`.
3. `benchmark_results.csv` and `benchmark_chart.png` generated on the submission machine.
4. Screenshot of the above terminal runs, if required by the submission portal.

### Correctness checks
The automated tests verify sorting order, a known knapsack optimum, shortest path and path reconstruction, rejection of negative Dijkstra edges, and a small nearest-neighbor tour.

### Limitations
The nearest-neighbor route is heuristic. The planner optimizes parcel value independently of route length, and deadline is a sorting tie-breaker rather than a hard delivery-time constraint. A destination shared by multiple parcels is visited once.

## Viva preparation
**Q: Why merge sort?** It has guaranteed O(p log p) time and is stable; the comparator supports priority and deadline ordering.  
**Q: Why dynamic programming for packing?** The 0/1 knapsack problem has overlapping subproblems and optimal substructure.  
**Q: Why does Dijkstra reject negative weights?** Its greedy finalization property requires non-negative edge weights.  
**Q: Is nearest-neighbor optimal?** No. It is a fast heuristic and can be trapped by locally attractive choices.  
**Q: What does the DP table represent?** The best total priority for each prefix of parcels and each capacity.  
**Q: What happens when no parcel fits?** The selected list is empty and the route remains at the hub.  
**Q: How can knapsack memory be reduced?** Use a one-dimensional array and iterate capacity from high to low for each parcel.

## Conclusion
The prototype demonstrates an end-to-end integration of the required algorithmic families and provides modular code, reproducible tests, and a benchmark workflow. The design makes algorithm assumptions explicit and provides a foundation for more realistic routing constraints.
