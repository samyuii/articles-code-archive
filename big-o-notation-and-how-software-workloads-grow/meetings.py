def has_clash(meetings):
    """True if any two meetings overlap. Times are minutes after midnight.

    >>> has_clash([(540, 600), (600, 660), (630, 690)])
    True
    """
    for i in range(len(meetings)):
        for j in range(i + 1, len(meetings)):
            start1, end1 = meetings[i]
            start2, end2 = meetings[j]
            if start1 < end2 and start2 < end1:
                return True
    return False


def has_clash_sorted(meetings):
    """Sort by start time, then compare each meeting with the next one.

    >>> has_clash_sorted([(540, 600), (600, 660), (630, 690)])
    True
    """
    ordered = sorted(meetings)
    for i in range(len(ordered) - 1):
        if ordered[i + 1][0] < ordered[i][1]:
            return True
    return False
