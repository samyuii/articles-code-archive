def most_guesses(n):
    """Most guesses the halving strategy needs for the numbers 1 to n."""
    guesses = 0
    while n > 0:
        n = n // 2        # the bigger part that can be left after a wrong guess
        guesses += 1
    return guesses

for n in [16, 1_000, 1_000_000, 2_000_000, 1_000_000_000]:
    print(f"{n:>13,} numbers: at most {most_guesses(n)} guesses")
