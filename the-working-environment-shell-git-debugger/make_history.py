# make_history.py: builds a practice repository with one bad commit in it.
# Usage: python3 make_history.py TOTAL BAD [BROKEN_FROM-BROKEN_TO]
import os, subprocess, sys

GOOD = "def scale(amount, servings_from, servings_to):\n    return amount * servings_to / servings_from\n"
BAD = GOOD.replace(" / ", " // ")            # the bug: whole-number division
BROKEN = GOOD.replace("):", ")")             # a syntax error: the file can't be imported

def git(*args):
    subprocess.run(["git", "-C", "recipes", "-c", "user.name=Practice",
                    "-c", "user.email=practice@example.com", *args], check=True, capture_output=True)

if os.path.exists("recipes"):
    sys.exit("Delete the old recipes folder first.")
total, bad = int(sys.argv[1]), int(sys.argv[2])
start, end = map(int, sys.argv[3].split("-")) if len(sys.argv) > 3 else (0, -1)
subprocess.run(["git", "init", "-q", "-b", "main", "recipes"], check=True)
for n in range(1, total + 1):
    code = BROKEN if start <= n <= end else BAD if n >= bad else GOOD
    with open("recipes/recipe.py", "w") as f:
        f.write(code)
    with open("recipes/notes.txt", "w") as f:
        f.write(f"{n} recipes so far\n")
    git("add", ".")
    git("commit", "-q", "-m", "Tidy up scale()" if n == bad else f"Add recipe {n}")
    if n == 1:
        git("tag", "v1.0")                   # the last release: we know it worked
print(f"Made recipes/ with {total} commits.")
