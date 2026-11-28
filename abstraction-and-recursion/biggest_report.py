def biggest(folder, how_many=3):
    sizes = [(folder_size(child), child.name) for child in folder.iterdir()]
    for size, name in sorted(sizes, reverse=True)[:how_many]:
        print(f"{size:>8,}  {name}")

biggest(top)
