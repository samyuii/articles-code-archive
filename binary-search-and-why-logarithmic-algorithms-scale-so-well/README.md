# Binary Search And Why Logarithmic Algorithms Scale So Well

Code for the article *Binary Search And Why Logarithmic Algorithms Scale So Well*: why a sorted list of a million items takes only about 20 looks to search, and how binary search goes wrong.

## Files

| File | What it is |
| --- | --- |
| `guessing_game.py` | "Play the guessing game in Python": guess a number between 1 and 1,000,000. |
| `most_guesses.py` | "Why 20 guesses are enough for a million". |
| `word_search.py` | "Binary search in Python": `find_word` on a sorted list of words. |
| `unsorted_addition.py` | "Binary search on unsorted data": adds a word in the wrong place. It continues `word_search.py`. |
| `case_demo.py` | Also from "Binary search on unsorted data": a list sorted without regard to case, and why the search has to use the same rule as the sort. |
| `autocomplete.py` | "Python's bisect module": a small autocomplete with `bisect_left`. |
| `challenge_bug.py` | The challenge at the end of the article. **It contains a bug on purpose**: find it before you run it. |
| `trace_search.py` | Prints `lo`, `hi` and `mid` at every step of `find_word`. It isn't in the article. |
| `play_driver.py` | Plays `guessing_game.py` by halving every time, and prints the game the way a terminal would show it. |
| `test_word_search.py` | Tests the search functions against a plain loop on 20,000 random sorted lists, and plays the game for every secret from 1 to 1,000,000. |

## Running it

```bash
python3 guessing_game.py
python3 most_guesses.py
python3 word_search.py
cat word_search.py unsorted_addition.py > unsorted.py && python3 unsorted.py
python3 play_driver.py 7          # 7 is the random seed: any whole number works
python3 test_word_search.py
```

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
```

