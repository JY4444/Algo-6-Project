import random
import math
import time
import matplotlib.pyplot as plt


# nearest neighbor code
# creates random city locations
def generate_cities(number_of_cities):
    cities = []

    for i in range(number_of_cities):
        x = random.randint(0, 100)
        y = random.randint(0, 100)

        cities.append((x, y))

    return cities


# finds the distance between two cities
def get_distance(city1, city2):
    x1, y1 = city1
    x2, y2 = city2

    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    return distance


# nearest neighbor algorithm
def nearest_neighbor(cities, source_index=0):
    if len(cities) < 2 or len(set(cities)) != len(cities):
        raise ValueError("Use at least two distinct city coordinates.")
    if not 0 <= source_index < len(cities):
        raise ValueError("Starting city index is out of range.")
    start_city = cities[source_index]

    current_city = start_city

    unvisited = cities.copy()
    unvisited.remove(start_city)

    route = [start_city]

    while len(unvisited) > 0:

        nearest_city = unvisited[0]
        shortest_distance = get_distance(current_city, nearest_city)

        for city in unvisited:

            distance = get_distance(current_city, city)

            # if distances tie, keep the first city in the list
            if distance < shortest_distance:
                shortest_distance = distance
                nearest_city = city

        route.append(nearest_city)

        current_city = nearest_city

        unvisited.remove(nearest_city)

    # returns back to starting city
    route.append(start_city)

    return route


# calculates the total distance of the route
def get_total_distance(route):
    total_distance = 0

    for i in range(len(route) - 1):
        total_distance += get_distance(route[i], route[i + 1])

    return total_distance


# shows the route on a graph
def show_route(route, number_of_cities):
    x_values = []
    y_values = []

    for city in route:
        x_values.append(city[0])
        y_values.append(city[1])

    plt.plot(x_values, y_values, marker="o")

    plt.title("Nearest Neighbor - " + str(number_of_cities) + " Cities")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.show()


# runs one test
# original nearest neighbor test
def run_test(number_of_cities):
    cities = generate_cities(number_of_cities)

    start_time = time.perf_counter()

    route = nearest_neighbor(cities)

    end_time = time.perf_counter()

    total_distance = get_total_distance(route)

    runtime = end_time - start_time

    print()
    print("Number of cities:", number_of_cities)
    print("Total route distance:", round(total_distance, 2))
    print("Runtime:", runtime, "seconds")

    return route, total_distance, runtime


# genetic algorithm code
# make random routes for the starting population
def create_population(cities, population_size):
    population = []

    for i in range(population_size):
        route = cities.copy()
        random.shuffle(route)
        route.append(route[0])
        population.append(route)

    return population


# keep the half with the shortest distances
def selection(population):
    population.sort(key=get_total_distance)
    selected = population[:len(population) // 2]
    return selected


# combine two routes without repeating cities
def crossover(parent1, parent2):
    parent1 = parent1[:-1]
    parent2 = parent2[:-1]

    size = len(parent1)
    start = random.randint(0, size - 2)
    end = random.randint(start + 1, size - 1)

    child = [None] * size
    child[start:end] = parent1[start:end]

    remaining_cities = []

    for city in parent2:
        if city not in child:
            remaining_cities.append(city)

    index = 0

    for i in range(size):
        if child[i] is None:
            child[i] = remaining_cities[index]
            index += 1

    child.append(child[0])
    return child


# sometimes swap two cities to change the route
def mutation(route, mutation_rate):
    route = route[:-1]

    if random.random() < mutation_rate:
        index1 = random.randint(0, len(route) - 1)
        index2 = random.randint(0, len(route) - 1)

        route[index1], route[index2] = route[index2], route[index1]

    # return to the starting city
    route.append(route[0])
    return route


# run the genetic algorithm
def genetic_algorithm(cities, population_size, generations,
                      mutation_rate, history=None):
    if len(cities) < 2 or len(set(cities)) != len(cities):
        raise ValueError("Use at least two distinct city coordinates.")

    if population_size < 2 or generations < 0:
        raise ValueError(
            "Population must be at least 2. Generations cannot be negative."
        )

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Mutation rate must be between 0 and 1.")

    population = create_population(cities, population_size)

    # save the starting distance
    if history is not None:
        history.append(min(map(get_total_distance, population)))

    for generation in range(generations):
        selected = selection(population)

        # keep the best half and make new routes
        new_population = selected.copy()

        while len(new_population) < population_size:
            parent1 = random.choice(selected)
            parent2 = random.choice(selected)

            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)
            new_population.append(child)

        population = new_population

        if history is not None:
            history.append(min(map(get_total_distance, population)))

    best_route = min(population, key=get_total_distance)
    return best_route


# use a seed so we can generate the same map again
def make_cities(count, seed):
    rng = random.Random(seed)
    cities = []

    for i in range(count):
        cities.append((rng.uniform(0, 100), rng.uniform(0, 100)))

    return cities


# show the genetic algorithm route
def show_ga_route(route, number_of_cities):
    x_values = []
    y_values = []

    for city in route:
        x_values.append(city[0])
        y_values.append(city[1])

    plt.plot(x_values, y_values, marker="o")
    plt.title("Genetic Algorithm - " + str(number_of_cities) + " Cities")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()


# run both algorithms on the same cities
def compare_algorithms(number_of_cities, show_graphs=True):
    cities = make_cities(number_of_cities, 100 + number_of_cities)

    # check the cities before running
    if len(cities) < 2 or len(set(cities)) != len(cities):
        raise ValueError("Use at least two distinct city coordinates.")

    population_size = 100
    generations = 200
    mutation_rate = 0.1
    random.seed(1000)

    # time just the algorithms
    # skip progress tracking while timing
    start_time = time.perf_counter()
    ga_route = genetic_algorithm(
        cities, population_size, generations, mutation_rate
    )
    ga_runtime = time.perf_counter() - start_time

    start_time = time.perf_counter()
    nn_route = nearest_neighbor(cities)
    nn_runtime = time.perf_counter() - start_time

    ga_distance = get_total_distance(ga_route)
    nn_distance = get_total_distance(nn_route)

    print()
    print("Number of cities:", number_of_cities)
    print("Population size:", population_size)
    print("Generations:", generations)
    print("Mutation rate:", mutation_rate)
    print("GA route:", [cities.index(city) for city in ga_route])
    print("GA distance:", round(ga_distance, 2))
    print("GA runtime:", ga_runtime, "seconds")
    print("Nearest neighbor route:",
          [cities.index(city) for city in nn_route])
    print("Nearest neighbor distance:", round(nn_distance, 2))
    print("Nearest neighbor runtime:", nn_runtime, "seconds")

    if show_graphs:
        # put each route in its own graph
        plt.figure()
        show_ga_route(ga_route, number_of_cities)
        plt.figure()
        show_route(nn_route, number_of_cities)

    return ga_route, nn_route, ga_runtime, nn_runtime


# main program
if __name__ == "__main__":
    city_sizes = [10, 25, 50]

    for size in city_sizes:
        compare_algorithms(size)
