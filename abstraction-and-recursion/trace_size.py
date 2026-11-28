backup = {"notes.txt": 1,
          "camera": {"beach.jpg": 4, "dinner.jpg": 3, "videos": {"sunset.mp4": 120}},
          "music": {}}

def size(item, name="backup", depth=0):
    indent = "    " * depth
    print(f"{indent}size({name}) starts")
    if not isinstance(item, dict):
        result = item
    else:
        result = 0
        for child_name, child in item.items():
            result += size(child, child_name, depth + 1)
    print(f"{indent}size({name}) returns {result}")
    return result

size(backup)
