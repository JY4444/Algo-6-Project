from tsp_combined import genetic_algorithm, nearest_neighbor, get_total_distance


# check a small map and an empty input
if __name__ == "__main__":
    cities = [(0, 0), (3, 4)]
    ga_route = genetic_algorithm(cities, 30, 20, 0.1)
    nn_route = nearest_neighbor(cities)
    for route in [ga_route, nn_route]:
        assert len(route) == 3
        assert route[0] == route[-1]
        assert set(route[:-1]) == set(cities)
        assert get_total_distance(route) == 10
    print("Both algorithms passed the two-city check.")

    try:
        genetic_algorithm([], 30, 20, 0.1)
    except ValueError as error:
        print("Invalid input rejected:", error)
    else:
        raise AssertionError("Empty input was accepted")
