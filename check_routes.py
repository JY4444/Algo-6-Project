import contextlib
import io
import math
import random
import unittest
from unittest.mock import patch

from tsp_combined import genetic_algorithm, nearest_neighbor, get_total_distance
from tsp_interface import parse_city, read_cities, read_integer, solve_custom, start_at_source


class RouteTests(unittest.TestCase):
    def test_two_cities(self):
        cities = [(0, 0), (3, 4)]
        for name, route, runtime in solve_custom(cities, 1):
            self.assertEqual(route, [(3, 4), (0, 0), (3, 4)])
            self.assertEqual(get_total_distance(route), 10)

    def test_tie_uses_input_order(self):
        cities = [(0, 0), (3, 4), (4, 3)]
        self.assertEqual(nearest_neighbor(cities)[1], (3, 4))
        reordered = [cities[0], cities[2], cities[1]]
        self.assertEqual(nearest_neighbor(reordered)[1], (4, 3))

    def test_nonzero_source_with_tie(self):
        cities = [(3, 4), (0, 0), (4, 3)]
        self.assertEqual(nearest_neighbor(cities, 1),
                         [cities[1], cities[0], cities[2], cities[1]])

    def test_all_custom_sources(self):
        cities = [(0, 0), (3, 4), (4, 3), (-2, 1)]
        for source in range(len(cities)):
            for name, route, runtime in solve_custom(cities, source):
                self.assertEqual(len(route), len(cities) + 1)
                self.assertEqual(route[0], cities[source])
                self.assertEqual(route[-1], cities[source])
                self.assertEqual(set(route[:-1]), set(cities))

    def test_rotation_preserves_distance(self):
        route = [(0, 0), (3, 4), (4, 3), (0, 0)]
        rotated = start_at_source(route, (3, 4))
        self.assertAlmostEqual(get_total_distance(rotated), get_total_distance(route))
        self.assertEqual(rotated, [(3, 4), (4, 3), (0, 0), (3, 4)])

    def test_invalid_maps(self):
        for cities in [[], [(0, 0)], [(0, 0), (0, 0)]]:
            with self.subTest(cities=cities):
                with self.assertRaises(ValueError):
                    solve_custom(cities, 0)
                with self.assertRaises(ValueError):
                    nearest_neighbor(cities)
                with self.assertRaises(ValueError):
                    genetic_algorithm(cities, 30, 20, 0.1)

    def test_invalid_source(self):
        for source in [-1, 2]:
            with self.assertRaises(ValueError):
                solve_custom([(0, 0), (3, 4)], source)
            with self.assertRaises(ValueError):
                nearest_neighbor([(0, 0), (3, 4)], source)

    def test_coordinate_parser(self):
        self.assertEqual(parse_city(' -2.5, 4 '), (-2.5, 4.0))
        self.assertEqual(parse_city('0 3'), (0.0, 3.0))
        for value in ['abc', '1', '1 2 3', 'nan 1', '1 inf']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_city(value)

    def test_nonfinite_map(self):
        with self.assertRaises(ValueError):
            solve_custom([(0, 0), (math.inf, 1)], 0)

    def test_city_entry_retries(self):
        entries = ['one', '1', '2', 'bad', '0,0', '0,0', '3,4']
        with patch('builtins.input', side_effect=entries), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(read_cities(), [(0, 0), (3, 4)])

    def test_source_entry_retries(self):
        with patch('builtins.input', side_effect=['bad', '-1', '2', '1']), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(read_integer('Source: ', 0, 1), 1)

    def test_ga_settings(self):
        cities = [(0, 0), (3, 4)]
        for population, generations, rate in [(1, 20, .1), (30, -1, .1),
                                               (30, 20, -.1), (30, 20, 1.1)]:
            with self.assertRaises(ValueError):
                genetic_algorithm(cities, population, generations, rate)

    def test_zero_generations(self):
        cities = [(0, 0), (3, 4), (4, 3)]
        random.seed(1000)
        route = genetic_algorithm(cities, 30, 0, .1)
        self.assertEqual(len(route), 4)
        self.assertEqual(route[0], route[-1])
        self.assertEqual(set(route[:-1]), set(cities))


if __name__ == '__main__':
    unittest.main(verbosity=2)
