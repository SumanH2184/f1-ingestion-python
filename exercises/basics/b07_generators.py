import csv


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
