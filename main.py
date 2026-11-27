"""Command-line entry point for Mini-Courier Planner."""

import argparse
import json
from pathlib import Path
from planner import plan_courier_trip


def main():
    parser = argparse.ArgumentParser(description="Plan parcel packing and delivery routes.")
    parser.add_argument("--data", default="data/sample.json", help="Path to input JSON dataset.")
    args = parser.parse_args()
    path = Path(args.data)
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    result = plan_courier_trip(data)

    print("\n" + "=" * 62)
    print("                 MINI-COURIER PLANNER")
    print("=" * 62)
    print(f"Hub: {data['hub']} | Vehicle capacity: {result['capacity']} kg")
    print("\n1. PARCEL PRIORITIZATION (Merge Sort)")
    for p in result["sorted_parcels"]:
        print(f"  {p['id']:>4} | priority={p['priority']:>2} | deadline={p['deadline']:>3} | "
              f"weight={p['weight']:>2} kg | destination={p['destination']}")
    print("\n2. OPTIMAL PACKING (0/1 Knapsack DP)")
    print("  Selected:", ", ".join(p["id"] for p in result["selected_parcels"]) or "None")
    print(f"  Total value: {result['packing_value']} | "
          f"Weight: {result['packing_weight']}/{result['capacity']} kg")
    print("\n3. SHORTEST DISTANCES FROM HUB (Dijkstra)")
    for node, distance in sorted(result["hub_distances"].items()):
        shown = "unreachable" if distance == float("inf") else f"{distance:g} km"
        print(f"  {node}: {shown}")
    print("\n4. APPROXIMATE DELIVERY TOUR (Nearest Neighbor)")
    print("  Route:", " -> ".join(result["tour"]))
    print(f"  Route length: {result['route_distance']:g} km")
    print("\nNote: nearest-neighbor is a heuristic, not a guaranteed optimal TSP solution.")
    print("=" * 62)


if __name__ == "__main__":
    main()
