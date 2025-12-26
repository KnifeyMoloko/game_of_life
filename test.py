"""
Module for testing the distributed Game of Life implementation.
"""

import logging
from sys import argv
from math import floor

import pygame
from grid import Grid
from test_patterns import TestPatterns

LOGGER = logging.getLogger()
logging.basicConfig(level=logging.DEBUG)

GRID_SIZE = 128
TEST_CYCLES = int(argv[1])
COLOR_WHITE = (0, 0, 0)
tests = list(argv[2:])
test_patterns = {
        "random": TestPatterns.random_pattern,
        "blinker": TestPatterns.central_blinker,
        }

def main():
    for test in tests:
        LOGGER.info("Running test for pattern: %s...", test)
        run_test(test_pattern=test)
        LOGGER.info("Test done")

    LOGGER.info("All tests done.")


def run_test(test_pattern: str):
    """Test runner function."""
    # Grid setup
    col, row = GRID_SIZE, GRID_SIZE
    grid = Grid(x_coord=col, y_coord=row)
    test_patterns[test_pattern](grid)

    # PyGame setup for the display
    screen_size = (1380, 900)
    pygame.init()  # pylint: disable=no-member
    screen = pygame.display.set_mode(screen_size)
    clock = pygame.time.Clock()
    running = True

    while running and grid.turns < TEST_CYCLES:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # pylint: disable=no-member
                running = False

        # grid.randomize(seed=random.randint(1, 10))
        screen.fill("white")

        for index, item in enumerate(grid.arr):
            item_width = floor(screen_size[0] / col)
            item_height = floor(screen_size[1] / row)
            top = (index // col) * item_height
            left = index % col * item_width
            pygame.draw.rect(
                surface=screen,
                color=COLOR_WHITE,
                rect=(left, top, item_width, item_height),
                width=100 if item == 1 else 1,
                border_radius=1,
            )
        pygame.display.flip()
        clock.tick(3)  # frames per-second
        grid.update()

    pygame.quit()  # pylint: disable=no-member


if __name__ == "__main__":
    main()
