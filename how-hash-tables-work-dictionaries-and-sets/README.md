# How hash tables work (dictionaries and sets)

Code for the article *How hash tables work (dictionaries and sets)*: build a tiny hash table in Python to see how dicts and sets find keys without searching, and why a list can't be a dictionary key.

## Files

| File | What it is |
| --- | --- |
| `hook.py` | The greenhouse script from the opening. **Fails on purpose** with `TypeError: unhashable type: 'list'`. |
| `tiny_dict.py` | `TinyDict`, the toy hash table from "Building a tiny hash table in Python". |
| `extensions.py` | Uses `TinyDict` for a phone-extension list and prints its buckets. |
| `growing_dict.py` | `GrowingDict`, which adds resizing ("Load factor and resizing"). |
| `bucket_lengths.py` | How long the buckets get, with and without resizing. |
| `sizes.py` | How the memory size of a real Python dict jumps as keys are added. |
| `lost_key.py` | "Why a list can't be a dictionary key": a key that changes after it's stored, and gets lost. |
| `dataclass_key.py` | "Equal keys need equal hashes". **Fails on purpose** with `TypeError: unhashable type: 'Cell'`. |
| `slow_on_purpose.py` | "Making a Python dict slow on purpose": a key type whose hashes all collide. |
| `test_tiny_dict.py` | Checks `TinyDict` and `GrowingDict` against Python's own dict on random operations. |
| `challenge_check.py` | Answer check for the challenge about deleting keys. Spoiler: try the challenge first. |
| `results/` | Output from the test machine: ten runs of `slow_on_purpose.py`, and the output of `challenge_check.py`. |

## Running it

Run everything from this folder, because the scripts import `tiny_dict.py` and `growing_dict.py`:

```bash
python3 extensions.py
python3 lost_key.py
python3 slow_on_purpose.py
python3 test_tiny_dict.py
```

Times in `slow_on_purpose.py` depend on your machine. What should match is the pattern: normal keys take about twice as long when the number of keys doubles, and colliding keys take about four times as long.

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
```

