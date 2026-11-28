class Cell:
    """A grid position that can be changed after it's created."""

    def __init__(self, row, col):
        self.row, self.col = row, col

    def __eq__(self, other):
        return (self.row, self.col) == (other.row, other.col)

    def __hash__(self):
        return hash((self.row, self.col))   # the hash follows the contents

cell = Cell(2, 5)
readings = {cell: 31}
cell.col = 6                                # the key changes inside the dict

print(len(readings))                        # the entry is still there...
print(cell in readings)                     # ...but no lookup can find it
print(Cell(2, 6) in readings)
print(Cell(2, 5) in readings)
