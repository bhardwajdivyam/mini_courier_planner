"""Integration layer for courier planning."""

from __future__ import annotations
from algorithms import (merge_sort_parcels, knapsack_01, dijkstra,
                        reconstruct_path, nearest_neighbor_tour)


def validate_dataset(data: dict):
    required = {"hub", "capacity", "parcels", "graph"}
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Dataset missing fields: {sorted(missing)}")
    hub = data["hub"]
    if hub not in data["graph"]:
        raise ValueError("Hub must be a graph node.")
    ids = set()
    for parcel in data["parcels"]:
        for field in ("id", "destination", "weight", "priority", "deadline"):
            if field not in parcel:
                raise ValueError(f"Parcel missing field {field!r}.")
        if parcel["id"] in ids:
            raise ValueError(f"Duplicate parcel id: {parcel['id']}")
        ids.add(parcel["id"])
        if parcel["destination"] not in data["graph"]:
            raise ValueError(f"Unknown destination: {parcel['destination']}")
        if int(parcel["weight"]) <= 0 or int(parcel["priority"]) < 0:
            raise ValueError("Parcel weight must be positive and priority non-negative.")
    return data


def plan_courier_trip(data: dict):
    """Run sorting, packing, shortest-path and approximate route planning."""
    validate_dataset(data)
    sorted_parcels = merge_sort_parcels(data["parcels"])
    selected, value, weight, dp_table = knapsack_01(sorted_parcels, int(data["capacity"]))

    # Visit only destinations represented by selected parcels, once each.
    destinations = list(dict.fromkeys(p["destination"] for p in selected))
    hub = data["hub"]
    distances_from_hub, _ = dijkstra(data["graph"], hub)

    # Build a metric closure: shortest-path distance between each required stop.
    required_nodes = [hub] + [node for node in destinations if node != hub]
    closure = {node: {} for node in required_nodes}
    path_details = {}
    for source in required_nodes:
        distances, previous = dijkstra(data["graph"], source)
        for target in required_nodes:
            if target != source and distances[target] != float("inf"):
                closure[source][target] = distances[target]
                path_details[(source, target)] = reconstruct_path(previous, target)

    if len(required_nodes) == 1:
        tour, route_distance = [hub], 0.0
    else:
        tour, route_distance = nearest_neighbor_tour(closure, hub)

    return {
        "sorted_parcels": sorted_parcels,
        "selected_parcels": selected,
        "packing_value": value,
        "packing_weight": weight,
        "capacity": int(data["capacity"]),
        "dp_table": dp_table,
        "destinations": destinations,
        "hub_distances": distances_from_hub,
        "tour": tour,
        "route_distance": route_distance,
        "path_details": path_details,
    }
