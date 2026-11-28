# Abstraction and recursion

Code for the article *Abstraction and recursion*: write a recursive function that totals a folder tree, see how a function can call itself, and spot the bugs that break recursion.

## Files

| File | What it is |
| --- | --- |
| `tiny_tree.py` | "Writing a recursive function in Python": the folder tree as nested dictionaries, and a function that adds up its sizes. |
| `trace_size.py` | "How a function can call itself": the same function, printing each call as it starts and returns. |
| `missing_return.py` | "Why a recursive function returns None". **Fails on purpose** with a `TypeError`. |
| `folder_size.py` | "Folder size on a real disk with pathlib". It builds a small test folder in a temporary directory and measures it. |
| `biggest_report.py` | "Changing a function without breaking its callers": a report of the biggest items. It continues `folder_size.py`. |
| `walk_version.py` | The same `folder_size` written with `os.walk`, as a drop-in replacement. |
| `symlink_loop.py` | "Symlink loops: when the base case never comes". Adds a link that points back up the tree. It continues `folder_size.py`. |
| `folder_size_safe.py` | The version that skips symbolic links, so the loop can't trap it. |
| `find_root_bug.py` | The challenge at the end of the article. **It contains a bug on purpose.** |
| `challenge_answer.py` | One fixed version of the challenge. Spoiler: try the challenge first. |
| `deep_tree.py` | 1,200 nested folders: the recursive version against the `os.walk` version. |
| `venv_check.py` | Measures a fresh virtual environment with all three `folder_size` versions. The numbers depend on your machine. |
| `test_examples.py` | Tests every version against a simple reference on 300 random folder trees (100 with a looping link), 2,000 random dictionary trees and some edge cases. |

## Running it

Most files run on their own:

```bash
python3 tiny_tree.py
python3 folder_size.py
python3 test_examples.py
```

Some listings continue an earlier one, the way the article builds them up. Join them first, then run the result:

```bash
cat folder_size.py biggest_report.py > report.py && python3 report.py
cat folder_size.py symlink_loop.py > loop.py && python3 loop.py          # ends with "Too many levels of symbolic links"
{ cat folder_size.py; sed '$d' symlink_loop.py; cat folder_size_safe.py; } > safe.py && python3 safe.py
```

To try `find_root_bug.py`, run it from inside a folder that has a `pyproject.toml` somewhere above it, and then from a folder that doesn't.

The symlink examples need a system that supports symbolic links (Linux or macOS; on Windows they need extra permissions).

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
$ python3.11 --version
Python 3.11.18
$ python3.12 --version
Python 3.12.3
```

