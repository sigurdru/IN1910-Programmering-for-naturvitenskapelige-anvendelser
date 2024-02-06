import labyrinths
import animation
import matplotlib.pyplot as plt
from typing import Optional
import numpy as np

class MazeWalker:
    def __init__(self,
                 M: int,
                 maze: np.ndarray,
                 rng,
                 r0 : Optional[tuple[int, int]] = [1, 1],
                 endpoints : Optional[list[tuple[int, int]]] = []) -> None:
        self._M = M
        self._maze = maze
        self._rng = rng
        self._positions = np.empty(shape = (2, self._M), dtype=int)
        self._endpoints = endpoints
        self._bool_array = np.ones(self._M, dtype=bool)
        self.initialize_walkers(r0)
        

    @property
    def M(self) -> int:
        return self._M
    
    @property
    def maze(self) -> np.ndarray:
        return self._maze
    
    @property
    def x(self) -> np.ndarray:
        return self._positions[0]
    
    @property
    def y(self) -> np.ndarray:
        return self._positions[1]

    def _remove_illegal(self, dr: np.ndarray) -> np.ndarray:
        new_positions = self._positions + dr
        idx = np.where(self._maze[new_positions[0,:], new_positions[1, :]] == False)
        dr[:, idx[0]] = 0
        return dr
    
    def not_finished(self) -> list[bool]:
        if (self._endpoints == []):
            return self._bool_array
        else:
            for end_position in self._endpoints:
              for i in range(self._M): 
                    if (end_position[0] == self._positions[0,i] and end_position[1] == self._positions[1,i]):
                        self._bool_array[i] = False
                        break
            return self._bool_array


    def initialize_walkers(self, r0: tuple[int, int]) -> None:
        if self._maze[r0[0], r0[1]] == False:
            raise labyrinths.InvalidSquareError("Invalid starting position")
        else:
            self._positions[0,:].fill(r0[0])
            self._positions[1,:].fill(r0[1])
    
    def move(self) -> None: 
        steps = self._rng.integers(-1, 2, size=(2, self._M))
        steps = self._remove_illegal(steps)
        bool_idx = self.not_finished()
        self._positions[:,bool_idx] += steps[:,bool_idx]




if __name__ == "__main__":
    maze = labyrinths.circular()
    rng = np.random.default_rng(1910)
    M = 500
    x0 = 100
    y0 = 100
    r0 = (x0, y0)
    walkers = MazeWalker(M, maze, rng, r0)

    anim = animation.Animation(walkers)
    anim.animate(N=200)

    """
    maze = labyrinths.layered_labyrinth(layers=2)
    rng = np.random.default_rng(1910)

    M = 100000
    line = maze.shape[1] - 2
    endpoints = labyrinths.get_legal_line(maze, y=1)
    walkers = MazeWalker(M, maze, rng, (54,29), endpoints = endpoints)
    walkers.move()
    anim = animation.Animation(walkers)
    anim.animate(2000, size=1, interval=5)
    pos = np.array([[41,41,41,1,2,2,2,2,2], [41,41,1,1,1,1,2,2,2]])
    x_positions_of_finishers = walkers._positions[0,np.where(walkers._positions[1] == 1)[0]]
    print("Numer of finishers = %i" %len(x_positions_of_finishers))

    plt.hist(x_positions_of_finishers)
    plt.title("Histogram of positions after 2000 steps")
    plt.xlabel("x-position")
    plt.ylabel("number of walkers")
    # plt.savefig("3h.png")
    """
