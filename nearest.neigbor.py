import random
import math
import time
import matplotlib.pyplot as plt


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
def nearest_neighbor(cities):
    start_city = cities[0]

    current_city = start_city

    unvisited = cities.copy()
    unvisited.remove(start_city)

    route = [start_city]

    while len(unvisited) > 0:

        nearest_city = unvisited[0]
        shortest_distance = get_distance(current_city, nearest_city)

        for city in unvisited:

            distance = get_distance(current_city, city)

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


# main program
city_sizes = [10, 25, 50]

for size in city_sizes:
    route, distance, runtime = run_test(size)

    show_route(route, size)