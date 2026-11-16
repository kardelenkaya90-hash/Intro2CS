plan = ["gym", "Polish class", "shopping", "cooking", "reading"]
print(plan)

print(plan[0])
print(plan[-1])

print(plan[1:4])
print(plan[::-1])

plan[1] = "swimming"
print(plan)

plan.append("cinema")
plan.insert(0, "yoga")
print(plan)

plan.remove("shopping")
print(plan)
weekend = ["hiking", "visiting friends"]
print(plan + weekend)

city = ("Poznan", "Poland", 52.41, 16.93)
print(city)

print(city[1])
print(city[-1])
print(type(city))

name, country, lat, lon = city
print(name)
print(lat)

city_list = list(city)
city_list[1] = "Turkey"
city = tuple(city_list)
print(city)

mine = {"pizza", "sushi", "pasta", "soup", "salad"}
friend = {"pizza", "burger", "soup", "kebab", "tacos"}

print(mine.union(friend))
print(mine.intersection(friend))
print(mine.difference(friend))
print(mine.symmetric_difference(friend))

words = {"cat": "kedi", "dog": "köpek", "house": "ev", "book": "kitap"}

print(words["cat"])
print(len(words))

words["apple"] = "elma"
words["house"] = "konut"
print(words)

words.update({"water": "su", "tree": "ağaç"})
print(words)

print(list(words.keys()))
print(list(words.values()))
print(list(words.items()))