def total_seconds(song_lengths):
    """Add up the length of every song in a playlist.

    >>> total_seconds([215, 187, 342, 260])
    1004
    """
    total = 0
    for length in song_lengths:
        total += length
    return total
