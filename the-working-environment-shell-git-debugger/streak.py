# This listing contains a bug: it's the one we debug below.
def longest_streak(days):
    """Return the longest run of days in a row with practice."""
    best = 0
    current = 0
    for practised in days:
        if practised:
            current += 1
        else:
            best = max(best, current)
            current = 0
    return best

week = [True, True, False, True, True, True, False]
print(longest_streak(week))     # 3, as expected

week = [True, True, False, True, True, True]
print(longest_streak(week))     # expected 3
