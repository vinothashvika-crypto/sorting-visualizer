import random
import unittest

from algorithms import ALGORITHMS


def run(algorithm, values):
    events = list(algorithm(values))
    return events


class SortingTest(unittest.TestCase):
    def test_every_algorithm_sorts_random_lists(self):
        rng = random.Random(0)
        for name, (algorithm, _) in ALGORITHMS.items():
            for size in (0, 1, 2, 3, 10, 57):
                with self.subTest(name, size=size):
                    values = [rng.randint(1, 20) for _ in range(size)]  # includes duplicates
                    expected = sorted(values)
                    run(algorithm, values)
                    self.assertEqual(values, expected)

    def test_sorted_and_reversed_input(self):
        for name, (algorithm, _) in ALGORITHMS.items():
            with self.subTest(name):
                ascending = list(range(30))
                run(algorithm, ascending)
                self.assertEqual(ascending, list(range(30)))
                descending = list(range(30, 0, -1))
                run(algorithm, descending)
                self.assertEqual(descending, list(range(1, 31)))

    def test_events_are_well_formed(self):
        for name, (algorithm, _) in ALGORITHMS.items():
            values = random.Random(1).sample(range(50), 25)
            for kind, i, j in run(algorithm, values):
                self.assertIn(kind, ("compare", "swap", "set"))
                self.assertTrue(0 <= i < 25)
                if kind != "set":
                    self.assertTrue(0 <= j < 25)

    def test_bubble_sort_stops_early_on_sorted_input(self):
        algorithm = ALGORITHMS["Bubble sort"][0]
        events = run(algorithm, list(range(100)))
        self.assertEqual(len(events), 99)  # one pass of comparisons, no swaps

    def test_n_log_n_algorithms_compare_less_than_quadratic_ones(self):
        values = random.Random(2).sample(range(500), 500)
        counts = {}
        for name, (algorithm, _) in ALGORITHMS.items():
            events = run(algorithm, values[:])
            counts[name] = sum(1 for e in events if e[0] == "compare")
        for fast in ("Merge sort", "Quick sort", "Heap sort"):
            self.assertLess(counts[fast], counts["Bubble sort"] / 5)


if __name__ == "__main__":
    unittest.main()
