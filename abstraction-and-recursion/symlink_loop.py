import os

os.symlink(top, top / "camera" / "back-to-top")   # a link that points back up the tree
print(folder_size(top))
