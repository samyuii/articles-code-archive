from dataclasses import dataclass

@dataclass
class Cell:
    row: int
    col: int

readings = {Cell(2, 5): 31}
