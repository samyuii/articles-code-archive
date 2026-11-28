backup = {
    "notes.txt": 1,
    "camera": {
        "beach.jpg": 4,
        "dinner.jpg": 3,
        "videos": {"sunset.mp4": 120},
    },
    "music": {},
}

def size(item):
    if not isinstance(item, dict):    # a file: its size is just the number
        return item
    total = 0
    for child in item.values():       # a folder: add up everything inside it
        total += size(child)
    return total

print(size(backup))
print(size(backup["camera"]))
