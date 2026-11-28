# The working environment: shell, Git, debugger

Code for the article *The working environment: shell, Git, debugger*: read a Python traceback, inspect a paused program with pdb, use exit codes, and let `git bisect` find the commit that broke your code.

## Files

| File | What it is |
| --- | --- |
| `club_report.py` | The running-club report from "How to read a Python traceback". It prints one line, then crashes with a `StatisticsError` on purpose. |
| `streak.py` | The practice-streak function from "Stepping through code with breakpoints". **It contains a bug on purpose**: it's the one the article finds with pdb. |
| `make_history.py` | Builds a practice Git repository called `recipes`, with one bad commit (and, if you ask, a run of commits that can't be imported). |
| `check_scale.py` | The check script that `git bisect run` uses. Keep it outside the `recipes` folder. |

## Running it

```bash
python3 club_report.py; echo "exit code: $?"
python3 -m pdb -c continue club_report.py      # post-mortem debugging after the crash
python3 -m pdb streak.py
```

The bisect example from the article: 200 commits, with the bug in commit 137.

```bash
python3 make_history.py 200 137
cd recipes
git bisect start
git bisect bad
git bisect good v1.0
git bisect run python3 ../check_scale.py
git bisect reset
cd ..
```

`make_history.py` refuses to overwrite an old `recipes` folder, so delete it before building a new one. The challenge at the end of the article uses `python3 make_history.py 500 321`, `200 137 90-120` and `200 137 100-136`.

Commit IDs will be different on your machine, but the commit messages, the order of the tests and the number of tests will match the article.

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
$ bash --version 
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>

This is free software; you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
$  head -n 1

$ git --version
git version 2.43.0
```

