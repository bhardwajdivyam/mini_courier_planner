import unittest
from algorithms import (merge_sort_parcels, knapsack_01, dijkstra,
                        reconstruct_path, nearest_neighbor_tour)


class AlgorithmTests(unittest.TestCase):
    def test_merge_sort_order(self):
        items = [
            {"id": "a", "priority": 2, "deadline": 5},
            {"id": "b", "priority": 4, "deadline": 8},
            {"id": "c", "priority": 4, "deadline": 3},
        ]
        self.assertEqual([x["id"] for x in merge_sort_parcels(items)], ["c", "b", "a"])

    def test_knapsack(self):
        items = [
            {"id": "a", "weight": 2, "priority": 3},
            {"id": "b", "weight": 3, "priority": 4},
            {"id": "c", "weight": 4, "priority": 5},
        ]
        selected, value, weight, _ = knapsack_01(items, 5)
        self.assertEqual(value, 7)
        self.assertEqual(weight, 5)
        self.assertEqual({p["id"] for p in selected}, {"a", "b"})

    def test_dijkstra_and_path(self):
        graph = {"A": {"B": 2, "C": 8}, "B": {"A": 2, "C": 3}, "C": {"A": 8, "B": 3}}
        distances, previous = dijkstra(graph, "A")
        self.assertEqual(distances["C"], 5)
        self.assertEqual(reconstruct_path(previous, "C"), ["A", "B", "C"])

    def test_dijkstra_rejects_negative_edges(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": {"B": -1}, "B": {}}, "A")

    def test_nearest_neighbor(self):
        graph = {"A": {"B": 2, "C": 5}, "B": {"A": 2, "C": 3},
                 "C": {"A": 5, "B": 3}}
        tour, distance = nearest_neighbor_tour(graph, "A")
        self.assertEqual(tour, ["A", "B", "C", "A"])
        self.assertEqual(distance, 10)


if __name__ == "__main__":
    unittest.main()
