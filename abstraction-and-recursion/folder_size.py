import tempfile
from pathlib import Path

def folder_size(path):
    if not path.is_dir():                 # a file: ask the operating system
        return path.stat().st_size
    total = 0
    for child in path.iterdir():          # a folder: add up everything inside it
        total += folder_size(child)
    return total

# Build the same small tree in a temporary folder, with sizes in bytes.
top = Path(tempfile.mkdtemp())
(top / "camera" / "videos").mkdir(parents=True)
(top / "music").mkdir()
(top / "notes.txt").write_bytes(b"x" * 1)
(top / "camera" / "beach.jpg").write_bytes(b"x" * 4)
(top / "camera" / "dinner.jpg").write_bytes(b"x" * 3)
(top / "camera" / "videos" / "sunset.mp4").write_bytes(b"x" * 120)

print(folder_size(top))
print(folder_size(top / "camera"))
