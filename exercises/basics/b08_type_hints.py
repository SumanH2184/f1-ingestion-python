import csv
from collections.abc import Iterable, Iterator
from dataclasses import dataclass


@dataclass
class City:
    name: str
    country: str
    population: int


def make_city(row: dict[str, str]) -> City:
    return City(row["city"], row["country"], int(row["population"]))


def read_cities(path: str) -> Iterator[City]:
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield make_city(row)


def cities_in(cities: Iterable[City], country: str) -> Iterator[City]:
    for city in cities:
        if city.country == country:
            yield city


def total_population(cities: Iterable[City]) -> int:
    total = 0
    for city in cities:
        total += city.population
    return total


def show(city: City) -> None:
    print(city.name, "has", city.population, "million people")


print(total_population(cities_in(read_cities("cities.csv"), "India")))
for city in read_cities("cities.csv"):
    show(city)


# print(total_population(cities_in(read_cities("cities.csv"), 91)))
# tokyo = City("Tokyo", "Japan", "37")
# print(tokyo)
