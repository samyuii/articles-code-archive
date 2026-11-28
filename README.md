# Articles Code Archive

The code from my articles, so you can run every example yourself instead of copying it from the page. Each folder belongs to one article and has its own README with what each file does and how to run it.

## Articles

In reading order:

| Article | Folder |
| --- | --- |
| What Actually Happens When You Open a Website | [`what-actually-happens-when-you-open-a-website`](what-actually-happens-when-you-open-a-website/) |
| The working environment: shell, Git, debugger | [`the-working-environment-shell-git-debugger`](the-working-environment-shell-git-debugger/) |
| Abstraction and recursion | [`abstraction-and-recursion`](abstraction-and-recursion/) |
| How computers store numbers and text | [`how-computers-store-numbers-and-text`](how-computers-store-numbers-and-text/) |
| C for Python programmers | [`c-for-python-programmers`](c-for-python-programmers/) |
| Big-O Notation And How Software Workloads Grow | [`big-o-notation-and-how-software-workloads-grow`](big-o-notation-and-how-software-workloads-grow/) |
| Binary Search And Why Logarithmic Algorithms Scale So Well | [`binary-search-and-why-logarithmic-algorithms-scale-so-well`](binary-search-and-why-logarithmic-algorithms-scale-so-well/) |
| How hash tables work (dictionaries and sets) | [`how-hash-tables-work-dictionaries-and-sets`](how-hash-tables-work-dictionaries-and-sets/) |
| Sorting and divide and conquer | [`sorting-and-divide-and-conquer`](sorting-and-divide-and-conquer/) |

From an earlier freeCodeCamp article:

| Article | Folder |
| --- | --- |
| Client-Side Form Handling with JavaScript | [`Client-Side Form Handling with JavaScript`](Client-Side%20Form%20Handling%20with%20JavaScript/) |

## What you need

- Python 3.11 or newer. Everything here was run on Python 3.13, and some folders were also checked on 3.11 and 3.12, as their READMEs say.
- For the C examples: a C compiler such as `gcc` or `clang`.
- A few folders need something extra (Git, `curl`, OpenSSL, NumPy or the `requests` package). Their READMEs say which.

The examples were tested on Linux (Ubuntu 24.04), not on macOS or Windows. On Windows, WSL is the easiest way to run the shell, symlink and C examples.

## A few things to know

- Some files **fail on purpose**, because the article is about that error. Each folder's README marks them.
- Some files are challenges with a bug in them. Try to find it before you run them.
- Timings depend on your machine, so your numbers will differ from the article's. What should match is the pattern, such as how much longer something takes when the input doubles.
- Files in a `results/` folder are output from the machine the article was tested on, kept for comparison.

Run each script from inside its own folder. Several scripts import other files from the same folder.
