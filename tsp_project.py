import random
import math


# add up the distance between each city in the route
def get_total_distance(route):
    total = 0

    for i in range(len(route) - 1):
        total += math.dist(route[i], route[i + 1])

    return total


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


# run the genetic algorithm for the chosen number of generations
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

    # save the starting distance if we are tracking progress
    if history is not None:
        history.append(min(map(get_total_distance, population)))

    for generation in range(generations):
        selected = selection(population)

        # keep the selected routes and fill the rest with children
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


# choose the closest unvisited city at each step
def nearest_neighbor(cities):
    if len(cities) < 2 or len(set(cities)) != len(cities):
        raise ValueError("Use at least two distinct city coordinates.")

    remaining = cities[1:]
    route = [cities[0]]

    while remaining:
        city = min(
            remaining,
            key=lambda city: math.dist(route[-1], city)
        )

        route.append(city)
        remaining.remove(city)

    route.append(route[0])
    return route


# use a seed so we can generate the same map again
def make_cities(count, seed):
    rng = random.Random(seed)
    cities = []

    for i in range(count):
        cities.append((rng.uniform(0, 100), rng.uniform(0, 100)))

    return cities


# run an example and compare the results
if __name__ == "__main__":
    cities = make_cities(10, 110)
    random.seed(1000)

    population_size = 100
    generations = 200
    mutation_rate = 0.1
    history = []

    best_route = genetic_algorithm(
        cities,
        population_size,
        generations,
        mutation_rate,
        history
    )

    nearest_route = nearest_neighbor(cities)

    print("Number of cities:", len(cities))
    print("Population size:", population_size)
    print("Generations:", generations)
    print("Mutation rate:", mutation_rate)
    print()

    print("GA route:", [cities.index(city) for city in best_route])
    print("GA distance:", round(get_total_distance(best_route), 2))
    print()

    print("Nearest neighbor route:",
          [cities.index(city) for city in nearest_route])
    print("Nearest neighbor distance:",
          round(get_total_distance(nearest_route), 2))
    print()

    print("Initial best distance:", round(history[0], 2))
    print("Final best distance:", round(history[-1], 2))
