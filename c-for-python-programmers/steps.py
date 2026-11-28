steps = [4200, 8100, 6500, 12000, 3900, 7600, 9800]

total = 0
for count in steps:
    total += count

print("total:", total)
print("average:", total / len(steps))
