"""Plays guessing_game.py by halving, echoing each typed guess like a terminal would."""
import builtins, random, sys
random.seed(int(sys.argv[1]))
low, high, last = 1, 1_000_000, None
def fake_input(prompt):
    global last
    last = (low + high) // 2
    print(prompt + str(last))
    return str(last)
real_print = builtins.print
def watch_print(*a, **k):
    global low, high
    real_print(*a, **k)
    if a and a[0] == "Higher": low = last + 1
    if a and a[0] == "Lower": high = last - 1
builtins.input, builtins.print = fake_input, watch_print
exec(open("guessing_game.py").read())
