import time
import maze_walker
import labyrinths
import numpy as np
import matplotlib.pyplot as plt
import pstats




def main():
    stats = pstats.Stats("maze.cprof")
    # Sorter på total tid og viser topp 10
    stats.sort_stats(pstats.SortKey.TIME).print_stats(10)
    # Sorter på total tid og viser kun metoder i filen drunk.py
    stats.sort_stats(pstats.SortKey.TIME).print_stats("drunk.py")


maze = labyrinths.example()
rng = np.random.default_rng(1910)
M_list = [10, 100, 1000, 10000, 100000]
time_list = []
N = 1000
for M in M_list:
    start_time = time.perf_counter()
    walkers = maze_walker.MazeWalker(M, maze, rng)
    for i in range(N):
        walkers.move()
    end_time = time.perf_counter()
    elapsed = end_time - start_time
    time_per_step = elapsed/N
    time_list.append(time_per_step)

# plt.loglog(M_list, time_list, label = "Time measured")
# plt.title("Time consumption to create and move walkers")
# plt.xlabel("Number of walkers")
# plt.ylabel("Time per step")
# plt.savefig("4a.png")


if __name__ == "__main__":
    main()