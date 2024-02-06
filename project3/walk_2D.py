import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

def random_walk2D(x0: np.ndarray, N : int) -> np.ndarray:
    x_positions = np.zeros(N + 1)
    x_positions[0] = x0[0]
    
    y_positions = np.zeros(N + 1)
    y_positions[0] = x0[1]

    x_steps = np.random.randint(-1, 2, N)
    y_steps = np.random.randint(-1, 2, N)

    x_positions[1:] = np.cumsum(x_steps) + x_positions[0]
    y_positions[1:] = np.cumsum(y_steps) + y_positions[0]

    positions = np.array([x_positions, y_positions ])
    return positions

def several_random_walk2D(N : int, M : int) -> np.ndarray:
    positions = np.zeros((M, 2, N + 1))
    for i in range(M):
        positions[i] = random_walk2D(x0 = [0,0], N = N)
    return positions


def plot_single_random_walk2D(positions : np.ndarray) -> None:
    plt.plot(positions[0][0], positions[1][0], 'bo', label="Initial position")
    plt.plot(positions[0][-1], positions[1][-1], 'ro', label="Final position")

    plt.plot(positions[0], positions[1], label = "Random walk")
    plt.title("Single random walker in 2D")
    plt.xlabel("x-position")
    plt.ylabel("y-position")
    plt.legend()
    plt.show()

def plot_several_random_walk2D(positions : np.ndarray) -> None:
    M = len(positions)
    for i in range(M):
        plt.plot(positions[i][0], positions[i][1], label = "Random walker %i" %i)
    plt.title("Several random walkers in 2D")
    plt.xlabel("x-position")
    plt.ylabel("y-position")
    plt.legend()
    plt.show()

def plot_last_positions(positions : np.ndarray) -> None:
    plt.scatter(positions[:,0,-1], positions[:,1,-1])
    plt.title("The last position of several walkers in 2D")
    plt.xlabel("x-position")
    plt.ylabel("y-position")
    plt.show()

def plot_mean_and_RMS(positions : np.ndarray, N : int) -> None:
    fig, (ax1, ax2) = plt.subplots(nrows = 1, ncols = 2, sharex=True)
    ax1.set_title("RMS")
    ax2.set_title("Mean")

    rms_analytical = np.sqrt(4/3*np.arange(N))
    mean_analytical = np.zeros(N)
    M_list = [10, 100, 1000]
    for M in M_list:
        x_positions_subgroup = positions[:M, 0]
        y_positions_subgroup = positions[:M, 1]

        mean_x = np.mean(x_positions_subgroup, axis=0)
        mean_y = np.mean(y_positions_subgroup, axis=0)

        rms = np.sqrt(
            np.mean(x_positions_subgroup**2, axis=0)
           + np.mean(y_positions_subgroup**2, axis=0)
          )

        ax1.plot(rms, label = "M = %i" %M)
        ax2.plot(mean_x, label = "M = %i for x" %M)
        ax2.plot(mean_y, label = "M = %i foy y" %M)


    ax1.plot(rms_analytical, label = "Analytical")
    ax1.set_xlabel('Steps')
    ax1.set_ylabel('RMS')
    ax2.plot(mean_analytical, label = "Analytical")
    ax2.set_xlabel('Steps')
    ax2.set_ylabel('Mean')

    fig.suptitle("RMS and mean for different population size M")
    ax1.legend()
    ax2.legend()
    plt.show()


if __name__ == "__main__":
    N = 50
    x0 = [3,2]
    positions = random_walk2D(x0, N)
    plot_single_random_walk2D(positions)

    M = 5
    N = 500
    positions = several_random_walk2D(N, M)
    plot_several_random_walk2D(positions)

    M = 1000
    N = 500
    positions = several_random_walk2D(N, M)
    plot_last_positions(positions)
    plot_mean_and_RMS(positions, N)
