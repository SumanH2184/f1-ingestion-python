import csv
from dataclasses import dataclass


def read_cities(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(" reading", row["city"])
            yield row


cities = read_cities("cities.csv")
print(cities)
print("Nothing has been read yet")
first = next(cities)
print("next gave", first["city"])
for row in cities:
    print("loop got", row["city"])


cities = read_cities("cities.csv")
total = 0
for row in cities:
    total += int(row["population"])
print("first pass:", total)

total = 0
for row in cities:
    total += int(row["population"])
print("second pass:", total)


def big_cities(rows):
    for row in rows:
        if int(row["population"]) > 20:
            yield row


def population(rows):
    for row in rows:
        yield int(row["population"])


print(sum(population(big_cities(read_cities("cities.csv")))))


@dataclass
class Result:
    driver: str
    team: str
    points: int


def read_results(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                result = Result(row["driver"], row["team"], int(row["points"]))
            except (ValueError, TypeError):
                print(f"skipping invalid row: {row}")
            else:
                yield result


results = read_results("results.csv")

for result in results:
    print(result)


def team_results(results, team):
    for result in results:
        if result.team == team:
            yield result


def points(results):
    for result in results:
        yield result.points


print(list(points(team_results(read_results("results.csv"), "McLaren"))))
print(list(points(team_results(read_results("results.csv"), "Ferrari"))))
print(list(points(team_results(read_results("results_bad.csv"), "McLaren"))))


mclaren_points = points(team_results(read_results("results.csv"), "McLaren"))

print("first sum:", sum(mclaren_points))
print("second sum:", sum(mclaren_points))

mclaren_points = points(team_results(read_results("results.csv"), "McLaren"))
print("fresh sum:", sum(mclaren_points))
