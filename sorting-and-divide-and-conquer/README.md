# Sorting and divide and conquer

Code for the article *Sorting and divide and conquer*: why merge sort and quicksort need far fewer steps than sorting one item at a time, how quicksort breaks on sorted input, and what `sorted()` does.

## Files

| File | What it is |
| --- | --- |
| `insertion_sort.py` | "Sorting papers by hand: insertion sort". |
| `merge.py` | "Merging two sorted piles". |
| `merge_sort.py` | "Merge sort: splitting all the way down". |
| `quick_sort_first.py` | "Quicksort: splitting by value", using the first paper as the pivot. |
| `quick_sort_random.py` | "Quicksort on already sorted input": the fix, with a random pivot. |
| `sorted_input.py` | The experiment from "Quicksort on already sorted input". It imports `quick_sort` from a file called `quick_sort.py` (see below). |
| `stable_marks.py` | "Stable sorting and ties". |
| `sorts.py` | Insertion sort, merge and merge sort in one file, for the scripts below to import. |
| `count_comparisons.py` | "Count the comparisons yourself". |
| `test_sorts.py` | Tests every sort in the article against `sorted()` on about 3,000 random and edge-case lists (empty, one item, many repeats, already sorted, reversed), including a check that ties stay in order. |
| `stats.py` | Reproduces the counts and timings quoted in the article. It takes about a minute, and the numbers vary a little from run to run. |

## Running it

```bash
python3 count_comparisons.py
python3 stable_marks.py
python3 -W error test_sorts.py
```

To see quicksort fail on sorted input, save the first-pivot version as `quick_sort.py`, the way the article does:

```bash
cp quick_sort_first.py quick_sort.py
python3 sorted_input.py        # ends with a RecursionError
cp quick_sort_random.py quick_sort.py
python3 sorted_input.py        # now it finishes
```

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
```

