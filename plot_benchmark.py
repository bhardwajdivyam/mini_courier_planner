"""Plot benchmark_results.csv. Requires matplotlib."""
import csv
import matplotlib.pyplot as plt

with open("benchmark_results.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
sizes = [int(r["n"]) for r in rows]
for field, label in [
    ("merge_sort_seconds", "Merge sort"),
    ("knapsack_seconds", "0/1 Knapsack DP"),
    ("dijkstra_seconds", "Dijkstra"),
    ("nearest_neighbor_seconds", "Nearest neighbor"),
]:
    plt.plot(sizes, [float(r[field]) for r in rows], marker="o", label=label)
plt.xlabel("Input size (n)")
plt.ylabel("Average runtime (seconds)")
plt.title("Mini-Courier Planner — Algorithm Runtime")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("benchmark_chart.png", dpi=180)
print("Saved benchmark_chart.png")
