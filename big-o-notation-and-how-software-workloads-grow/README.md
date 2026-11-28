# Big-O Notation And How Software Workloads Grow

Code for the article *Big-O Notation And How Software Workloads Grow*: predict how Python code slows down as its input grows, and spot the one line that turns a fast loop into a slow one.

## Files

| File | What it is |
| --- | --- |
| `backup.py` | The photo-backup functions from the opening: `photos_to_upload` (slow, checks a list) and `photos_to_upload_fast` (uses a set). |
| `meetings.py` | The meeting-clash functions: `has_clash` (compares every pair) and `has_clash_sorted` (sorts first). |
| `playlist.py` | "Linear time: one loop over a playlist". |
| `playlist_recursive.py` | "Big-O of a recursive function". |
| `doubling.py` | The doubling experiment from "Testing the predictions with a doubling experiment". It takes 5 or 6 seconds. |
| `challenge.py` | The challenge at the end of the article: predict, then run. |
| `test_correctness.py` | Tests every function in the article against a simple, obviously correct version, on about 45,000 inputs. |
| `count_steps.py` | Counts the steps the article counts by hand, by adding counters to the real functions. |
| `growth_table.py` | The growth table: steps for each growth class, and a rough time at a measured speed. |
| `predict_check.py` | The article's "predict at 10 times the data" example, checked against real runs. |
| `small_n.py` | On tiny inputs, the slow versions aren't slow. |
| `cost_per_photo.py` | Time per photo of the fast version as the list grows. |
| `load_challenge.py` | A helper that loads `newest_first` from `challenge.py` without running its timings. |
| `opening_claim.py` | Extra run, about 5 minutes: the opening example at 100 photos, then 16,000 to 128,000. |
| `predict_order_check.py` | Extra run, about 1 minute: `has_clash` on meetings in creation order and shuffled. |
| `challenge_answer_check.py` | Extra run, about 3 minutes: the challenge at 1,000,000 lines, and two faster fixes. Spoiler: try the challenge first. |
| `results/` | Output from the test machine: ten runs of `doubling.py`, and the output of the extra runs above. |

## Running it

Run everything from this folder, because the scripts import each other:

```bash
python3 doubling.py
python3 test_correctness.py
python3 challenge.py
```

Your times will be different from the article's. What should match is how they grow: about 4 times longer when the input doubles for the quadratic versions, and about 2 times for the linear ones.

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
```

