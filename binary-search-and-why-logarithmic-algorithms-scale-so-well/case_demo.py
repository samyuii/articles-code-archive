from bisect import bisect_left

fruit = sorted(["cherry", "Date", "apple", "elderberry", "Banana"], key=str.lower)
print(fruit)
print("Banana" < "apple")
print(bisect_left(fruit, "Date"))                  # wrong: "Date" is at position 3
print(bisect_left(fruit, "date", key=str.lower))   # searches by the sort's own rule
