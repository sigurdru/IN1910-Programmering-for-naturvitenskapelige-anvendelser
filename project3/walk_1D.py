import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

def random_walk1D(x0 : float, 
                  N : int) -> np.ndarray:
    
    positions = np.zeros(N + 1)
    positions[0] = x0
    # steps = 2 * np.random.randint(2, size=N) - 1
    steps = np.random.randint(-1, 2, N)
    positions[1:] = np.cumsum(steps) + positions[0]
    return positions

def several_random_walk1D(x0 : np.ndarray, 
                          N : int, 
                          M : int) -> np.ndarray:
    
    positions = np.zeros((N + 1, M))
    positions[0, :] = x0
    # steps = 2 * np.random.randint(2, size=(N, M)) - 1
    steps = np.random.randint(-1,2, size=(N, M))
    positions[1:, :] = np.cumsum(steps, axis=0) + positions[0, :]
    return positions

def plot_single_random_walk1D(positions : np.ndarray) -> None:
    plt.plot(positions)
    plt.title("Single random walker in 1D")
    plt.xlabel("Steps")
    plt.ylabel("Position")
    plt.show()

def plot_several_random_walk1D(positions : np.ndarray) -> None:
    plt.plot(positions, alpha = 0.1, color = "k")
    plt.title("Several random walkers in 1D")
    plt.xlabel("Steps")
    plt.ylabel("Position")
    plt.show()

def plot_mean(positions : np.ndarray) -> None:
    mean = np.mean(positions, axis=1)
    mean_analytical = np.zeros(len(positions[:,0]))
    plt.plot(mean)
    plt.plot(mean_analytical)
    plt.show()

def plot_RMS(positions : np.ndarray) -> None:
    rms = np.sqrt(np.mean(positions**2, axis=1))
    rms_analytical = np.sqrt(2/3*np.arange(len(positions[:,0])))
    plt.plot(rms)
    plt.plot(rms_analytical)
    plt.show()

def plot_mean_and_RMS(positions : np.ndarray) -> None:
    fig, (ax1, ax2) = plt.subplots(nrows = 1, ncols = 2, sharex=True)
    ax1.set_title("RMS")
    ax2.set_title("Mean")

    rms_analytical = np.sqrt(2/3*np.arange(len(positions[:,0])))
    mean_analytical = np.zeros(len(positions[:,0]))
    M_list = [10, 100, 1000]
    for M in M_list:
        positions_subgroup = positions[:, :M]
        mean = np.mean(positions_subgroup, axis=1)
        rms = np.sqrt(np.mean(positions_subgroup**2, axis=1))
        ax1.plot(rms, label = "M = %i" %M)
        ax2.plot(mean, label = "M = %i" %M)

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


def print_mean(positions : np.ndarray) -> None:
    mean = np.mean(positions[-1])
    print("Mean: %f" %mean)

def print_RMS(positions : np.ndarray) -> None:
    rms = np.sqrt(np.mean(positions[-1]**2))
    print("RMS: %f" %rms)

    



if __name__ == "__main__":
    N = 50
    x0 = 0
    positions = random_walk1D(x0, N)
    plot_single_random_walk1D(positions)

    N = 500
    M = 1000
    x0 = np.zeros(M)
    # x0 = np.random.rand(M)*100 # <- testing of initional position
    positions = several_random_walk1D(x0, N, M)
    plot_several_random_walk1D(positions)

    plot_mean(positions)
    plot_RMS(positions)
    print_mean(positions)
    print_RMS(positions)
    plot_mean_and_RMS(positions)