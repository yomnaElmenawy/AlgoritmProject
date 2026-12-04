# tests/test_paths_and_optimizers.py
import itertools
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.core_data import CairoTransportData
from algorithms.dijkstra import DijkstraRouter, find_all_paths
from algorithms.Dynamic import PublicTransitScheduler
from algorithms.greedy import TrafficSignalOptimizer


class TestFindAllPaths(unittest.TestCase):

    def setUp(self):
        self.network = CairoTransportData()
        self.network.build_cairo_network()

    def test_paths_are_simple_and_have_correct_endpoints(self):
        paths = find_all_paths(self.network, "Maadi", "Zamalek", max_paths=10)
        self.assertGreater(len(paths), 0)
        for path, _ in paths:
            self.assertEqual(path[0], "Maadi")
            self.assertEqual(path[-1], "Zamalek")
            self.assertEqual(len(path), len(set(path)), "path revisits a node")

    def test_paths_are_sorted_by_time(self):
        times = [t for _, t in find_all_paths(self.network, "Helwan", "Giza", max_paths=10)]
        self.assertEqual(times, sorted(times))

    def test_reported_time_matches_edge_weights(self):
        for path, total in find_all_paths(self.network, "Shubra", "Dokki", max_paths=5):
            recomputed = sum(self.network.get_edge_weight(a, b) for a, b in zip(path, path[1:]))
            self.assertAlmostEqual(total, recomputed)

    def test_dijkstra_is_never_worse_than_any_enumerated_path(self):
        for start, end in [("Nasr City", "Giza"), ("Helwan", "Zamalek"), ("Maadi", "Shubra")]:
            _, best, _ = DijkstraRouter.find_shortest_path(self.network, start, end)
            for _, t in find_all_paths(self.network, start, end, max_paths=10):
                self.assertLessEqual(best, t + 1e-9)


class TestDynamicProgramming(unittest.TestCase):

    def test_bus_schedule_matches_brute_force(self):
        demand = [120, 40, 300, 80, 210, 60]
        for buses in range(0, 5):
            result = PublicTransitScheduler.optimize_bus_schedule(demand, buses, len(demand))
            best = max(
                (sum(c) for k in range(buses + 1) for c in itertools.combinations(demand, k)),
                default=0,
            )
            self.assertEqual(result["max_passengers_served"], best)
            self.assertLessEqual(result["buses_used"], buses)
            served = sum(demand[i] for i in result["allocated_time_slots"])
            self.assertEqual(served, result["max_passengers_served"])

    def test_road_maintenance_matches_brute_force_and_budget(self):
        roads = [("R1", 3, 5), ("R2", 7, 2), ("R3", 4, 4), ("R4", 9, 1)]
        costs = [4, 3, 5, 2]
        budget = 9
        result = PublicTransitScheduler.road_maintenance_resource_allocation(roads, budget, costs)

        best = 0
        for k in range(len(roads) + 1):
            for combo in itertools.combinations(range(len(roads)), k):
                if sum(costs[i] for i in combo) <= budget:
                    best = max(best, sum(roads[i][1] * roads[i][2] for i in combo))
        self.assertEqual(result["max_condition_improvement"], best)
        self.assertLessEqual(result["total_cost"], budget)

    def test_memoized_route_planning_reuses_cache(self):
        network = CairoTransportData()
        network.build_cairo_network()
        memo = {}
        first = PublicTransitScheduler.memoized_route_planning(network, "Maadi", "Giza", memo)
        self.assertIn(("Maadi", "Giza"), memo)
        memo[("Maadi", "Giza")] = ("cached", 0)
        self.assertEqual(
            PublicTransitScheduler.memoized_route_planning(network, "Maadi", "Giza", memo),
            ("cached", 0),
        )
        self.assertIsNotNone(first[0])


class TestGreedySignals(unittest.TestCase):

    def test_green_time_is_proportional_and_sums_to_cycle(self):
        result = TrafficSignalOptimizer.optimize_signal_timing(
            ["A", "B", "C"], {"A": 100, "B": 300, "C": 200}, cycle_time=90)
        times = result["green_time_per_intersection"]
        self.assertAlmostEqual(sum(times.values()), 90, delta=0.2)
        self.assertGreater(times["B"], times["C"])
        self.assertGreater(times["C"], times["A"])

    def test_zero_traffic_returns_same_shape_with_equal_split(self):
        result = TrafficSignalOptimizer.optimize_signal_timing(["A", "B", "C"], {}, cycle_time=90)
        self.assertEqual(result["green_time_per_intersection"], {"A": 30.0, "B": 30.0, "C": 30.0})

    def test_no_intersections_does_not_crash(self):
        result = TrafficSignalOptimizer.optimize_signal_timing([], {}, cycle_time=90)
        self.assertEqual(result["green_time_per_intersection"], {})


if __name__ == "__main__":
    unittest.main()
