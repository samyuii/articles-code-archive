"""Checks claims the article makes in prose or footnotes (not in listings)."""
import math, struct, sys
import numpy as np

assert sys.byteorder == "little"                              # footnote: byte order on our machine
assert 2 ** 100 == 1267650600228229401496703205376 and len(str(2 ** 100)) == 31
assert 2 ** 64 == 18446744073709551616                        # "about 18 billion billion"
assert struct.unpack(">f", bytes.fromhex("41200000"))[0] == 10.0
bits = format(int.from_bytes(struct.pack(">f", 10.0), "big"), "032b")
assert (bits[0], bits[1:9], bits[9:]) == ("0", "10000010", "01" + "0" * 21)
assert int("10000010", 2) - 127 == 3
assert sys.float_info.mant_dig == 53
assert math.ulp(1.0) == 2 ** -52 and 2.2e-16 < math.ulp(1.0) < 2.3e-16  # "about 0.0000000000000002"
assert 1.1e-10 < math.ulp(1e6) < 1.2e-10                      # "about a ten-billionth"
assert math.ulp(2.0 ** 53) == 2.0
assert 3_000_000 / 86_400 > 34.7                              # "about 35 days"
assert 2_147_483_647 / (2000 * 60 * 24 * 365) > 2.0           # "about two years"
assert 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 == 0.9999999999999999
assert (sum([0.1] * 10) == 1.0) == (sys.version_info >= (3, 12))  # footnote on sum()
assert math.fsum([0.1] * 10) == 1.0
assert round(2.5) == 2 and round(2.675, 2) == 2.67
nan = float("nan"); assert nan != nan
assert ~0 == -1
assert len("🇯🇵") == 2                                         # the flag is two code points
assert len("Ж" * 10) == 10 and len(("Ж" * 10).encode()) == 20  # 20 bytes = 10 Cyrillic letters
assert 0xe9 >> 4 == 0b1110                                    # e9 starts a 3-byte sequence
for ch, n in [("A", 1), ("7", 1), ("?", 1), ("é", 2), ("ñ", 2), ("ж", 2), ("€", 3), ("中", 3), ("😀", 4)]:
    assert len(ch.encode("utf-8")) == n, ch                   # the UTF-8 table's examples
assert "Café".encode("utf-8").decode("cp1252") == "CafÃ©"
print("all prose and footnote claims checked:", sys.version.split()[0], "NumPy", np.__version__)
import json
assert json.loads('{"id": 9007199254740993}')["id"] == 9007199254740993     # Python's json keeps big ints
assert "Café".encode("cp1252").decode("utf-8", errors="ignore") == "Caf"     # "ignore" throws characters away
print("json and errors='ignore' claims checked")
