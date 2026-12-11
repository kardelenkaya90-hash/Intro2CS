words = 100
days = 0
# Loop: repeat one day of learning until I know 1000 words
while words < 1000:
    words = words - words * 0.02 + 30
    days += 1

print("Days:", days)
print("Words:", round(words, 1))

prices = [2, 4, 12, 25, 8, 33]
total = 0
count = 0
# Loop: print every price and add it to the total
for p in prices:
    print(p)
    total += p
    count += 1

print("Total:", total)
print("Average:", total / count)

above_ten = 0

# Loop: count the prices that are above 10
for p in prices:
    if p > 10:
        above_ten += 1

print("Above 10:", above_ten)


words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
irregular = {"child": "children", "mouse": "mice"}
plurals = []
# Loop: find the plural of every word, keep it in the list, print it with its vowels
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
# Loop: add up the lengths of the plurals one by one, stop when the total reaches 30
while total < 30:
    total += len(plurals[index])
    index += 1

print("Plurals needed:", index)