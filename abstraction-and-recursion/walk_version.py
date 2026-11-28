import os

def folder_size(path):
    if not path.is_dir():
        return path.stat().st_size
    total = 0
    for folder, subfolders, files in os.walk(path):
        for name in files:
            total += os.path.getsize(os.path.join(folder, name))
    return total
