def best_day(steps):
    best = 0
    for i in range(1, len(steps)):
        if steps[i] > steps[best]:
            best = i
    return best


steps = [4200, 8100, 6500, 12000, 3900, 7600, 9800]
print("best day:", best_day(steps))
