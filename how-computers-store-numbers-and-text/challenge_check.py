"""Answers to the article's five questions. Spoiler: try them yourself first."""
import numpy as np, unicodedata

print("1.", repr(np.array([200, 100], dtype=np.uint8) + 100))
print("2.", 0.5 + 0.25 == 0.75, "but", 1.1 + 2.2 == 3.3)
city = "München"
print("3.", city.encode("utf-8").decode("cp1252"), "<- ü is", f"U+{ord('ü'):04X}", city.encode("utf-8")[1:3].hex(" "))
print("4.", [float(x) for x in (9007199254740993, 9007199254740994, 9007199254740995)])
for name in ("Aleksandra Kowalski", "Александра Ковальски"):
    print("5.", name, len(name), "characters,", len(name.encode("utf-8")), "bytes")
