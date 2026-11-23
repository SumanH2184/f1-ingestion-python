import csv
from dataclasses import dataclass


@dataclass
class City:
    name: str
    country: str
    population: int


pune = City("Pune", "India", 7)
print(pune)
print(pune.name)
print(pune.population + 1)


def load_cities(path):
    cities = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            city = City(row["city"], row["country"], int(row["population"]))
            cities.append(city)
    return cities


cities = load_cities("cities.csv")
print(len(cities))
print(cities[0])


for city in cities:
    if city.population > 20:
        print(city.name, "is big")


@dataclass
class Result:
    driver: str
    team: str
    points: int


def load_results(path):
    results = []
    bad_rows = 0
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                result = Result(row["driver"], row["team"], int(row["points"]))
            except (ValueError, TypeError):
                print(f"Skipping invalid row: {row}")
                bad_rows += 1
            else:
                results.append(result)
    return results, bad_rows


results, bad = load_results("results.csv")
print(len(results), "results,", bad, "bad")
print(results[0])


def points_per_team(results):
    total_points = {}
    for result in results:
        if result.team not in total_points:
            total_points[result.team] = 0
        total_points[result.team] += result.points
    return total_points


print(points_per_team(results))
print(points_per_team([]))
bad_file_results, bad = load_results("results_bad.csv")
print(len(bad_file_results), "results,", bad, "bad")
print(points_per_team(bad_file_results))

short_results, bad = load_results("results_short.csv")
print((len(short_results), "results,", bad, "bad"))
print(points_per_team(short_results))
