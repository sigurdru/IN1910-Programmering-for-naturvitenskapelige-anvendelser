# import pytest
import numpy as np
import labyrinths
from maze_walker import MazeWalker

def test_remove_illegal():
    maze = labyrinths.example()
    rng = np.random.default_rng(1910)
    M = 9
    x0 = 3
    y0 = 3
    r0 = (x0, y0)
    walkers = MazeWalker(M, maze, rng, r0)
    dr = np.zeros((2, M), dtype=int)
    possible_directions = [-1, 0, 1]
    i = 0
    for dx in possible_directions:
        for dy in possible_directions:
            dr[0, i] = dx
            dr[1, i] = dy
            i+=1
    solutions = np.array([[ 0, -1,  0,  0,  0,  0,  0,  1,  0],
                          [ 0,  0,  0, -1,  0,  1,  0,  0,  0]])
    
    assert((walkers._remove_illegal(dr) == solutions).all())
