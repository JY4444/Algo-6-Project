import math
import random
import time
from pathlib import Path

import matplotlib.pyplot as plt
from tsp_combined import genetic_algorithm, nearest_neighbor, get_total_distance


# turn the typed coordinates into a city
def parse_city(text):
    parts = text.replace(",", " ").split()
    if len(parts) != 2:
        raise ValueError("Enter two numbers, for example: 3, 4")
    x = float(parts[0])
    y = float(parts[1])
    city = (x, y)
    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Enter numbers other than infinity or NaN.")
    return city


# keep asking until the number is valid
def read_integer(prompt, minimum, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                raise ValueError()
            return value
        except ValueError:
            if maximum is None:
                print("Enter a whole number of at least", minimum)
            else:
                print("Enter a whole number from", minimum, "to", maximum)


# get the cities one at a time
def read_cities():
    count = read_integer("Number of cities (at least 2): ", 2)
    cities = []
    for index in range(count):
        while True:
            try:
                city = parse_city(input(f"City {index} coordinates (x, y): "))
                if city in cities:
                    raise ValueError("That city already exists. Enter different coordinates.")
                cities.append(city)
                break
            except ValueError as error:
                print("Invalid input:", error)
    return cities


def start_at_source(route, source):
    # start at the chosen city without changing the route distance
    tour = route[:-1]
    index = tour.index(source)
    tour = tour[index:] + tour[:index]
    return tour + [source]


# run both algorithms on the entered cities
def solve_custom(cities, source_index):
    if len(cities) < 2 or len(set(cities)) != len(cities):
        raise ValueError("Use at least two distinct city coordinates.")
    for city in cities:
        if len(city) != 2:
            raise ValueError("Each city needs an x and y coordinate.")
        for value in city:
            if not math.isfinite(value):
                raise ValueError("Enter numbers other than infinity or NaN.")
    if not 0 <= source_index < len(cities):
        raise ValueError("Starting city index is out of range.")

    random.seed(1000)
    start = time.perf_counter()
    ga_route = genetic_algorithm(cities, 100, 200, 0.1)
    ga_time = time.perf_counter() - start
    ga_route = start_at_source(ga_route, cities[source_index])

    start = time.perf_counter()
    nn_route = nearest_neighbor(cities, source_index)
    nn_time = time.perf_counter() - start
    return [("Genetic Algorithm", ga_route, ga_time),
            ("Nearest Neighbor", nn_route, nn_time)]


# put the two routes next to each other
def plot_results(cities, source_index, results):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, (name, route, runtime) in zip(axes, results):
        x_values = []
        y_values = []
        for city in route:
            x_values.append(city[0])
            y_values.append(city[1])
        ax.plot(x_values, y_values, "o-")
        for index, city in enumerate(cities):
            ax.annotate(str(index), city, xytext=(5, 5), textcoords="offset points")
        source = cities[source_index]
        ax.scatter(*source, s=150, marker="*", color="red", zorder=3,
                   label=f"Source: city {source_index}")
        order = " -> ".join(str(cities.index(city)) for city in route)
        ax.set_title(f"{name}\nDistance: {get_total_distance(route):.2f}")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.text(0.5, -0.25, "Path: " + order, transform=ax.transAxes,
                ha="center", fontsize=9, wrap=True)
        ax.set_aspect("equal", adjustable="datalim")
        ax.grid(alpha=0.3)
        ax.legend()
    fig.suptitle("Custom city input")
    fig.tight_layout(rect=(0, 0.12, 1, 0.96))
    return fig


def main():
    print("TSP custom input")
    print("City numbers start at 0. Enter coordinates as x, y or x y.")
    cities = read_cities()
    source_index = read_integer("Starting city index: ", 0, len(cities) - 1)
    results = solve_custom(cities, source_index)
    lines = ["Custom city input", f"Cities: {cities}",
             f"Starting city: {source_index}",
             "GA: population 100, generations 200, mutation rate 0.1, seed 1000",
             "NN ties: use the first tied city in the input list.",
             "The GA route is shown from the chosen starting city."]
    for name, route, runtime in results:
        order = " -> ".join(str(cities.index(city)) for city in route)
        lines.extend(["", name, "Path: " + order,
                      f"Distance: {get_total_distance(route):.6f}",
                      f"Runtime: {runtime:.9f} seconds"])
    print("\n".join(lines))

    output = Path(__file__).resolve().parent / "custom_results"
    output.mkdir(exist_ok=True)
    (output / "custom_run.txt").write_text("\n".join(lines) + "\n")
    fig = plot_results(cities, source_index, results)
    fig.savefig(output / "custom_routes.png", dpi=160, bbox_inches="tight")
    print("Saved custom_run.txt and custom_routes.png to", output)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
