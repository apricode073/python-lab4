import csv
import tempfile
import unittest
from pathlib import Path
from lab4 import (Stack, bubble_sort, merge_sort, fibonacci_iterative,
                      fibonacci_recursive, random_data, sorted_data,
                      reversed_data, nearly_sorted_data, duplicate_data)
from lab4.benchmark import run_benchmark


class FibonacciTests(unittest.TestCase):
    def test_values(self):
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for f in (fibonacci_iterative, fibonacci_recursive):
            for n, value in enumerate(expected):
                with self.subTest(function=f.__name__, n=n):
                    self.assertEqual(f(n), value)

    def test_invalid_input(self):
        for f in (fibonacci_iterative, fibonacci_recursive):
            with self.assertRaises(ValueError):
                f(-1)
            for value in (1.5, "2", None, True):
                with self.assertRaises(TypeError):
                    f(value)


class SortingTests(unittest.TestCase):
    def test_cases(self):
        cases = [[], [5], [1, 2, 3], [3, 2, 1], [3, 1, 3, 1],
                 [-5, 0, -2, 4], [2, 2, 2], random_data(100, seed=42)]
        for sort in (bubble_sort, merge_sort):
            for data in cases:
                with self.subTest(sort=sort.__name__, data=data):
                    original = data.copy()
                    result = sort(data)
                    self.assertEqual(result, sorted(original))
                    self.assertEqual(data, original)
                    self.assertIsNot(result, data)

    def test_wrong_type(self):
        for sort in (bubble_sort, merge_sort):
            for data in ((1, 2), "123", None, [1, "2"], [1.5], [True]):
                with self.assertRaises(TypeError):
                    sort(data)


class StackTests(unittest.TestCase):
    def test_operations(self):
        stack = Stack()
        self.assertFalse(stack)
        self.assertEqual(len(stack), 0)
        stack.push(10)
        stack.push(20)
        self.assertTrue(stack)
        self.assertEqual(len(stack), 2)
        self.assertEqual(stack.peek(), 20)
        self.assertEqual(len(stack), 2)
        self.assertEqual(stack.pop(), 20)
        self.assertEqual(stack.pop(), 10)
        self.assertFalse(stack)

    def test_empty(self):
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.peek()


class GeneratorTests(unittest.TestCase):
    generators = (random_data, sorted_data, reversed_data,
                  nearly_sorted_data, duplicate_data)

    def test_seed(self):
        for generator in self.generators:
            with self.subTest(generator=generator.__name__):
                self.assertEqual(generator(100, seed=42), generator(100, seed=42))
                self.assertEqual(len(generator(100, seed=42)), 100)
                self.assertEqual(generator(0, seed=42), [])
                self.assertEqual(len(generator(1, seed=42)), 1)

    def test_properties(self):
        self.assertEqual(sorted_data(5), [0, 1, 2, 3, 4])
        self.assertEqual(reversed_data(5), [4, 3, 2, 1, 0])
        self.assertEqual(sorted(random_data(100, 42)), list(range(100)))
        self.assertNotEqual(random_data(100, 42), random_data(100, 43))
        nearly = nearly_sorted_data(100, 42)
        self.assertEqual(sorted(nearly), list(range(100)))
        self.assertNotEqual(nearly, list(range(100)))
        self.assertLessEqual(sum(a != b for a, b in zip(nearly, range(100))), 10)
        self.assertLessEqual(len(set(duplicate_data(100, 42))), 5)

    def test_invalid_size(self):
        for generator in self.generators:
            with self.assertRaises(ValueError):
                generator(-1)
            with self.assertRaises(TypeError):
                generator(1.5)


class BenchmarkTests(unittest.TestCase):
    def test_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.csv"
            rows = run_benchmark(sizes=[10], repeats=5, output=path)
            self.assertEqual(len(rows), 10)
            with path.open(encoding="utf-8", newline="") as file:
                saved = list(csv.DictReader(file))
            self.assertEqual(len(saved), 10)
            for row in saved:
                self.assertEqual(row["repeats"], "5")
                self.assertGreaterEqual(float(row["median_ms"]), float(row["min_ms"]))

    def test_repeats(self):
        with self.assertRaises(ValueError):
            run_benchmark(repeats=4)


if __name__ == "__main__":
    unittest.main()
