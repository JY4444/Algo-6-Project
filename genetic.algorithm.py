import random
import math


# finds the distance between two cities
def get_distance(city1, city2):
    x1, y1 = city1
    x2, y2 = city2

    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    return distance


# calculates the total distance of the route
def get_total_distance(route):
    total_distance = 0

    for i in range(len(route) - 1):
        total_distance += get_distance(route[i], route[i + 1])

    return total_distance


#genetic algorithm code

def create_population(cities, population_size):
    population = []

    for i in range(population_size):
        route = cities.copy()
        random.shuffle(route)
        route.append(route[0])
        population.append(route)

    return population


#selection
def selection(population):
    population.sort(key=get_total_distance)
    selected = population[:len(population) // 2]
    return selected


#crossover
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


#mutation
def mutation(route, mutation_rate):
    route = route[:-1]
    if random.random() < mutation_rate:
        index1 = random.randint(0, len(route) - 1)
        index2 = random.randint(0, len(route) - 1)
        route[index1], route[index2] = route[index2], route[index1]

    route.append(route[0])
    return route


#main genetic
def genetic_algorithm(cities, population_size, generations, mutation_rate):
    population = create_population(cities, population_size)

    for generation in range(generations):
        selected = selection(population)
        new_population = selected.copy()
        while len(new_population) < population_size:
            parent1 = random.choice(selected)
            parent2 = random.choice(selected)
            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)
            new_population.append(child)
        population = new_population

    #best route
    best_route = min(population, key=get_total_distance)
    return best_route
