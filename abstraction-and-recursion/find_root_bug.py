from pathlib import Path

def find_project_root(folder):
    """Return the nearest folder, going upwards, that contains pyproject.toml."""
    if (folder / "pyproject.toml").exists():
        return folder
    return find_project_root(folder.parent)

print(find_project_root(Path.cwd()))
