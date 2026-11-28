def folder_size(path):
    if path.is_symlink():                 # a link: its files are counted where they really are
        return 0
    if not path.is_dir():
        return path.stat().st_size
    total = 0
    for child in path.iterdir():
        total += folder_size(child)
    return total

print(folder_size(top))
