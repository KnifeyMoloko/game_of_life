"""
Grid class module. Central class for updating the whole of the GoL grid.
"""

import logging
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
        self.arr.fill(0)
        self.logger = logging.getLogger(self.__class__.__name__)

    def update(self) -> None:
        """
        Updates the grid values.
        """
        self.turns += 1
        working_reference = np.copy(self.arr)

        for index, cell in enumerate(working_reference):
            neighbours = self.get_cell_neighbours(working_reference, index)
            live_neighbours = [n for n in neighbours if n == 1]

            # Calculate the status of the cell
            # if I'm dead and I have exactly 3 live neighbours, I become alive
            if not cell and len(live_neighbours) == 3 and all(live_neighbours):
                self.arr[index] = 1
            elif cell:
                # if I'm alive and have fewer than 2 alive neighbours, I die
                if len(live_neighbours) < 2:
                    self.arr[index] = 0
                # if I'm alive and I have 2 or 3 alive neighbours, I live
                elif len(live_neighbours) in range(2, 4):
                    self.arr[index] = 1
                # if I'm alive and have more than 3 alive neighbours, I die
                elif len(live_neighbours) > 3:
                    self.arr[index] = 0

    def setup_board_with_single_blinker(self):
        col = self.x // 2
        row = self.y // 2  # center row (0-based)
        indices = [
            (row - 1) * self.x + col,
            row * self.x + col,
            (row + 1) * self.x + col,
        ]
        print(f"Indices: {indices}")
        for i in indices:
            self.arr[i] = 1

    def randomize(self, seed: int = 1):
        """
        Randomly flips the values in the grid to create a
        random pattern.
        """
        np.random.seed(seed)
        self.arr = np.random.random_integers(low=0, high=1, size=self.x * self.y)

    def get_cell_neighbours(self, reference_array, cell_index: int) -> tuple[int]:
        """
        Get's the members of a given cell in the reference_array (frozen board),
        returns a tuple with the alive / dead boolean values for the neighbours.
        https://excalidraw.com/#json=6vD91ToQ_-3EHh5PO3eg2,njuDPJosxKE6IoN7ntkJxA
        """
        if cell_index % self.x == 0 and cell_index not in (
            0,
            ((self.x * self.y) - self.x),
        ):
            # leftomst (w/out top and bottom cells) column rules
            neighbours = (
                reference_array[cell_index - self.x],
                reference_array[cell_index - self.x + 1],
                reference_array[cell_index + 1],
                reference_array[cell_index + self.x],
                reference_array[cell_index + self.x + 1],
            )
        elif cell_index % self.x == 0 and cell_index == 0:
            # top-left cell rules
            neighbours = (
                reference_array[cell_index + 1],
                reference_array[cell_index + self.x],
                reference_array[cell_index + self.x + 1],
            )
        elif cell_index % self.x == self.x - 1 and cell_index == self.x - 1:
            # top-right cell rules
            neighbours = (
                reference_array[cell_index - 1],
                reference_array[cell_index + self.x - 1],
                reference_array[cell_index + self.x],
            )
        elif cell_index % self.x == 0 and cell_index == ((self.x * self.y) - self.x):
            # bottom-left cell rules
            neighbours = (
                reference_array[cell_index - self.x],
                reference_array[cell_index - self.x + 1],
                reference_array[cell_index + 1],
            )
        elif cell_index == (self.x * self.y - 1):
            # bottom-right cell rules
            neighbours = (
                reference_array[cell_index - self.x - 1],
                reference_array[cell_index - self.x],
                reference_array[cell_index - 1],
            )
        elif cell_index % self.x == self.x - 1 and cell_index not in (
            self.x - 1,
            (self.x * self.y) - 1,
        ):
            # rightmost (w/out top and bottom cells) column rules
            neighbours = (
                reference_array[cell_index - self.x - 1],
                reference_array[cell_index - self.x],
                reference_array[cell_index - 1],
                reference_array[cell_index + self.x - 1],
                reference_array[cell_index + self.x],
            )
        elif cell_index in range(1, self.x - 1):
            # top row (without leftmost and rightmost cells) rules
            neighbours = (
                reference_array[cell_index - 1],
                reference_array[cell_index + 1],
                reference_array[cell_index + self.x - 1],
                reference_array[cell_index + self.x],
                reference_array[cell_index + self.x + 1],
            )
        elif cell_index in range((self.x * self.y) - self.x + 1, (self.x * self.y) - 1):
            # bottom row (without leftoms and rightomst cells) rules
            neighbours = (
                reference_array[cell_index - self.x - 1],
                reference_array[cell_index - self.x],
                reference_array[cell_index - self.x + 1],
                reference_array[cell_index - 1],
                reference_array[cell_index + 1],
            )
        else:
            # middle-of-the-board-rules
            neighbours = (
                reference_array[cell_index - self.x - 1],
                reference_array[cell_index - self.x],
                reference_array[cell_index - self.x + 1],
                reference_array[cell_index - 1],
                reference_array[cell_index + 1],
                reference_array[cell_index + self.x - 1],
                reference_array[cell_index + self.x],
                reference_array[cell_index + self.x + 1],
            )

        return neighbours
