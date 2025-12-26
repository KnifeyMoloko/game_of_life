"""This module contains helper methods for testing well known recurring 
Game of Life patterns. This is meant to help with manually testing the behavior
 of the simulation. A regression test would involve running through the 
 different patterns for the board setup and checking if they evolve in the 
 expected way. This could be more handled with a more strict and formal check 
 for the evolution of the underlying array, but a manual check should be 
 sufficient."""

import numpy as np
from grid import Grid

class TestPatterns:
    @classmethod
    def random_pattern(
            cls,
            grid: Grid,
            seed: int = 1
            ) -> None:
        """
        Randomly flips the values in the grid to create a
        random pattern.
        """
        np.random.seed(seed)
        grid.arr = np.random.random_integers(low=0, high=1, size=grid.x * grid.y)


    @classmethod
    def central_blinker(
            cls,
            grid: Grid,
            ) -> None:
        """
        Setup the array to have a single "blinker" placed 
        in the middle of the board.
        """
        col = grid.x // 2
        row = grid.y // 2  # center row (0-based)
        indices = [
            (row - 1) * grid.x + col,
            row * grid.x + col,
            (row + 1) * grid.x + col,
        ]
        print(f"Indices: {indices}")
        for i in indices:
            grid.arr[i] = 1
