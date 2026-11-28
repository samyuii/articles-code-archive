def total_recursive(song_lengths):
    """The same total, written recursively.

    >>> total_recursive([215, 187, 342, 260])
    1004
    """
    if not song_lengths:
        return 0
    return song_lengths[0] + total_recursive(song_lengths[1:])
