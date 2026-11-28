"""Tests both best_day versions (Python and the C one through ctypes)
against an obviously correct reference: the first index of the maximum."""
import ctypes
import pathlib
import random
import sys

from best_day import best_day as best_day_py

lib = ctypes.CDLL(str(pathlib.Path(sys.argv[1]).resolve()))
lib.best_day.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int]
lib.best_day.restype = ctypes.c_int


def best_day_c(steps):
    arr = (ctypes.c_int * len(steps))(*steps)
    return lib.best_day(arr, len(steps))


def reference(steps):
    return steps.index(max(steps))


cases = [[5], [0, 0], [3, 9, 9], [9, 3, 9], [-1, -5], [7] * 7,
         [2**31 - 1, -2**31], [4200, 8100, 6500, 12000, 3900, 7600, 9800]]
rng = random.Random(2026)
for _ in range(10_000):
    n = rng.randint(1, 40)
    cases.append([rng.randint(-50, 50) for _ in range(n)])

for steps in cases:
    want = reference(steps)
    assert best_day_py(steps) == want, steps
    assert best_day_c(steps) == want, steps
print(f"best_day: {len(cases)} cases, Python and C both match the reference")
