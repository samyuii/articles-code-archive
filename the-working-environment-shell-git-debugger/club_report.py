from statistics import mean

RUNS = [
    {"runner": "Ana", "km": 5.0, "minutes": 27.5},
    {"runner": "Ben", "km": 10.0, "minutes": 58.0},
    {"runner": "Ana", "km": 8.0, "minutes": 46.4},
]

def average_pace(runs, runner):
    paces = [r["minutes"] / r["km"] for r in runs if r["runner"] == runner]
    return mean(paces)

def report(runs, names):
    for name in names:
        print(f"{name}: {average_pace(runs, name):.2f} min/km")

report(RUNS, ["Ana", "ben"])
