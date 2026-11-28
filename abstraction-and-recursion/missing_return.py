backup = {"notes.txt": 1,
          "camera": {"beach.jpg": 4, "dinner.jpg": 3, "videos": {"sunset.mp4": 120}},
          "music": {}}

def size(item):
    if not isinstance(item, dict):
        return item
    total = 0
    for child in item.values():
        total += size(child)
    # the last line, return total, is missing

print(size(backup))
