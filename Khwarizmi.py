words = 100
days = 0
while words < 1000:
    words = words - words * 0.02 + 30
    days += 1

print("Days:", days)
print("Words:", round(words, 1))

prices = [2, 4, 12, 25, 8, 33]
total = 0
count = 0
for p in prices:
    print(p)
    total += p
    count += 1

print("Total:", total)
print("Average:", total / count)

above_ten = 0

for p in prices:
    if p > 10:
        above_ten += 1

print("Above 10:", above_ten)


words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
irregular = {"child": "children", "mouse": "mice"}
plurals = []
for word in words:
    if word in irregular:
        plural = irregular[word]
    elif word[-1] in ("s", "x", "z"):
        plural = word + "es"
    elif word[-1] == "y" and word[-2] not in ("a", "e", "i", "o", "u"):
        plural = word[:-1] + "ies"
    else:
        plural = word + "s"
    plurals.append(plural)

    vowels = 0
    # Loop: count the vowels of this plural, letter by letter
    for letter in plural:
        if letter in "aeiou":
            vowels += 1

    print(word, plural, vowels)

total = 0
index = 0
while total < 30:
    total += len(plurals[index])
    index += 1

print("Plurals needed:", index)