import os, sys, tempfile
from pathlib import Path

def folder_size(path):
    if not path.is_dir():
        return path.stat().st_size
    total = 0
    for child in path.iterdir():
        total += folder_size(child)
    return total

def folder_size_walk(top):
    total = 0
    for folder, subfolders, files in os.walk(top):
        for name in files:
            total += os.path.getsize(os.path.join(folder, name))
    return total

top = Path(tempfile.mkdtemp())
p = top
os.chdir(top)
rel = Path(".")
for i in range(1200):
    rel = rel / "d"
    os.mkdir(rel)
(rel / "f.txt").write_text("hello")
for name, fn in [("recursive", folder_size), ("os.walk", folder_size_walk)]:
    try:
        print(sys.version.split()[0], name, fn(Path(".")))
    except RecursionError as e:
        print(sys.version.split()[0], name, "RecursionError:", e)
