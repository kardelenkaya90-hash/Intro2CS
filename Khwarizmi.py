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
