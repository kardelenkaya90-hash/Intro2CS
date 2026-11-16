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