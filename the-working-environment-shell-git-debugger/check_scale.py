# check_scale.py: keep this file outside the repository.
import sys
sys.path.insert(0, ".")          # import recipe.py from the folder we run in

try:
    from recipe import scale
except SyntaxError:
    sys.exit(125)                # this commit can't be tested: ask bisect to skip it

result = scale(3, 4, 6)          # 3 eggs for 4 people, scaled to 6 people
print("scale(3, 4, 6) =", result)
sys.exit(0 if result == 4.5 else 1)
