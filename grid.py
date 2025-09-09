"""
Grid class module. Central class for updating the whole of the GoL grid.
"""

import numpy as np


class Grid:
    x: int
    y: int
    turns: int
    arr: np.ndarray

    def __init__(self, x_coord: int, y_coord: int):
        self.x = x_coord
        self.y = y_coord
        self.turns = 0
        self.arr = np.arange(self.x * self.y)

    def update(self) -> None:
        """
        Updates the grid values.
        """
        self.turns += 1

    def randomize(self, seed: int = 1):
        """
        Randomly flips the values in the grid to create a
        random pattern.
        """
        np.random.seed(seed)
        self.arr = np.random.random_integers(low=0, high=1, size=self.x * self.y)
