from dataclasses import dataclass


@dataclass
class Day:
    name: str
    steps: int


tue = Day("Tuesday", 8100)
print(f"{tue.name}: {tue.steps} steps")

p = tue
p.steps = 9000
print(f"{tue.name}: {tue.steps} steps")
