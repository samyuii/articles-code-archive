# How computers store numbers and text

Code for the article *How computers store numbers and text*: why `0.1 + 0.2` isn't `0.3`, why counters turn negative, and why "é" can be two bytes.

## Files

| File | What it is |
| --- | --- |
| `same_bytes.py` | "The same bytes, read three ways": four bytes read as a whole number, a float and text. |
| `show_bytes.py` | "See the bytes of any text in Python": code points and UTF-8 bytes for any string. |
| `trip_fix.py` | "Fixing the trip-splitting script". |
| `facts_check.py` | Checks the facts the article states in its text and footnotes, such as how a float is split into bits. Needs NumPy. |
| `challenge_check.py` | Answers to the five questions at the end of the article. Spoiler: try them yourself first. Needs NumPy. |

The short Python sessions in the article (the lines starting with `>>>`) and the two JavaScript lines aren't in separate files. Type them into the Python prompt, or into `node`, to try them.

## Running it

```bash
python3 same_bytes.py
python3 show_bytes.py
python3 trip_fix.py
pip install numpy              # only for the two check scripts
python3 facts_check.py
python3 challenge_check.py
```

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
$ python3 -c "import numpy; print(numpy.__version__)"
2.5.3
$ node --version
v22.23.5
```

