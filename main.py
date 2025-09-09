"""
Main module for the distributed Game of Life implementation
in Python.

Author: Maciej Cisowski
"""

import logging
import random
from math import floor

import pygame
from grid import Grid

LOGGER = logging.getLogger()
logging.basicConfig(level=logging.DEBUG)


def main():
    """
    Main function.
    """
    # Grid setup
    col = 64
    row = 64
    grid = Grid(x_coord=col, y_coord=row)
    grid.randomize()

    # PyGame setup for the display
    screen_size = (1380, 900)
    pygame.init()  # pylint: disable=no-member
    screen = pygame.display.set_mode(screen_size)
    clock = pygame.time.Clock()
    running = True
    color_white = (0, 0, 0)

    while running and grid.turns < 1000:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # pylint: disable=no-member
                running = False

        grid.update()
        grid.randomize(seed=random.randint(1, 10))
        screen.fill("white")

        for index, item in enumerate(grid.arr):
            item_width = floor(screen_size[0] / col)
            item_height = floor(screen_size[1] / row)
            top = (index // col) * item_height
            left = index % col * item_width
            pygame.draw.rect(
                surface=screen,
                color=color_white,
                rect=(left, top, item_width, item_height),
                width=100 if item == 1 else 1,
                border_radius=1,
            )
        pygame.display.flip()
        clock.tick(1)

    pygame.quit()  # pylint: disable=no-member

    LOGGER.info("\n\n%s\n", grid.arr)


if __name__ == "__main__":
    LOGGER.info("Running...")
    main()
    LOGGER.info("DONE")
