# One fixed version of the challenge. Spoiler: try the challenge in the article first.
from pathlib import Path

def find_project_root(folder):
    if (folder / "pyproject.toml").exists():
        return folder
    if folder.parent == folder:           # reached the top: "/" or a drive like C:\
        return None
    return find_project_root(folder.parent)

print(find_project_root(Path.cwd()))
