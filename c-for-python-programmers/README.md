# C for Python programmers

Code for the article *C for Python programmers*: one small program in both languages, what C leaves you to keep track of, and CPython's own `len()` function.

## Files

| File | What it is |
| --- | --- |
| `steps.py`, `steps.c` | "The same program in Python and C": total and average of a week of step counts. |
| `typo.py`, `typo.c` | The same program with a misspelled variable, to compare Python's error at run time with C's error at compile time. |
| `average_fixed.c` | The C version that prints the average with its decimal part, instead of cutting it to a whole number. |
| `array_size.c` | "Passing an array to a C function": why `sizeof` gives a different answer inside the function. |
| `best_day.py`, `best_day.c` | Find the day with the most steps, in both languages. |
| `test_best_day.py` | Tests both `best_day` versions (the C one through `ctypes`) against a simple reference on random lists and edge cases. |
| `pointer.c`, `pointer_like.py` | "Pointer syntax: the star and the ampersand", and the closest Python comparison. |
| `day_string.c` | "C strings end with a zero byte". |
| `day_struct.c`, `day_struct.py` | "Structs and the arrow operator", with a dataclass for comparison. |
| `off_by_one.py`, `off_by_one.c` | Reading one item past the end of a list: Python raises `IndexError`, C reads whatever is in memory. |
| `c_rules.py` | "Try C's rules from Python with ctypes". |
| `challenge.c` | The challenge at the end of the article. **It contains a bug on purpose.** |

## Running it

```bash
python3 steps.py
gcc -Wall -Wextra -o steps steps.c && ./steps
```

To build with the extra checks the article uses (these catch out-of-bounds reads and similar mistakes):

```bash
gcc -Wall -Wextra -Werror -fsanitize=address,undefined -o steps steps.c && ./steps
```

`typo.c` is meant to fail to compile. `off_by_one.c` compiles, but its total changes from run to run and machine to machine, which is the point of that section.

To run the `best_day` tests, build the C function as a shared library first:

```bash
gcc -Wall -Wextra -Werror -fPIC -shared -o libbd.so best_day.c
python3 test_best_day.py ./libbd.so
```

The CPython code quoted in the article comes from the [v3.15.2 tag of the CPython repository](https://github.com/python/cpython/tree/v3.15.2).

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
$ gcc --version 
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
Copyright (C) 2023 Free Software Foundation, Inc.
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
$  head -n 1

$ clang --version 
Ubuntu clang version 18.1.3 (1ubuntu1)
Target: x86_64-pc-linux-gnu
Thread model: posix
InstalledDir: /usr/bin
$  head -n 1

```

