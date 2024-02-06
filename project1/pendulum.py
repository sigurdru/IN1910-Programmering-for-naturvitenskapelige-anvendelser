# Importing standard stuff
import numpy as np
import matplotlib.pyplot as plt
import os
from typing import Optional
from dataclasses import dataclass

# Importing my packages
from ode import ODEModel, plot_ode_solution

@dataclass
class PendulumResults:
    time: np.ndarray
    solution: np.ndarray
    L: float
    g: float

    @property
    def num_states(self) -> int:
        return len(self.solution)
    
    @property
    def num_timepoints(self) -> int:
        return len(self.solution[0])
    
    @property
    def x(self) -> np.ndarray:
        return self.L*np.sin(self.solution[0])

    @property
    def y(self) -> np.ndarray:
        return -self.L*np.cos(self.solution[0])
    
    @property
    def potential_energy(self) -> np.ndarray:
        return self.g*(self.y + self.L)
    
    @property
    def vx(self) -> np.ndarray:
        return np.gradient(self.x, self.time)

    @property
    def vy(self) -> np.ndarray:
        return np.gradient(self.y, self.time)

    @property
    def kinetic_energy(self) -> np.ndarray:
        return 0.5*(self.vx**2 + self.vy**2)
    
    @property
    def total_energy(self) -> np.ndarray:
        return self.kinetic_energy + self.potential_energy

class Pendulum(ODEModel):
    def __init__(self, theta: float, omega: float, L: Optional[float]=1, g: Optional[float] = 9.81) -> None:
        self.theta = theta
        self.L = L
        self.g = g
        self._num_states = 2


    def __call__(self, t: float, u: np.ndarray) -> np.ndarray:
        dtheta_dt = u[1]
        domega_dt = -self.g*np.sin(u[0])/self.L
        dudt = np.array([dtheta_dt, domega_dt])
        return dudt        

    
    @property
    def num_states(self) -> int:
        return self._num_states
    

class DampenedPendulum(Pendulum):
    def __init__(self, 
                 theta: float, 
                 omega: float, 
                 L: Optional[float] = 1, 
                 g: Optional[float] = 9.81,
                 B: Optional[float] = 1) -> None:
        Pendulum.__init__(self, theta = theta, omega = omega, L = L, g = g)
        self.B = B

    def __call__(self, t: float, u: np.ndarray) -> np.ndarray:
        dtheta_dt = u[1]
        # Litt usikkker på hvorfor det under ikke fungerer
        # domega_dt = Pendulum.__call__(self, t = t, u = u) - self.B*u[1]
        domega_dt = -self.g/self.L * np.sin(u[0]) - self.B*u[1]
        dudt = np.array([dtheta_dt, domega_dt])
        return dudt

def exercise_2b() -> None:
    u0 = np.array([np.pi/6, 0.35])
    T = 10.
    dt = 0.001
    L = 1
    g = 9.81

    model = Pendulum(u0[0], u0[1])
    results = model.solve(u0, T, dt, model="Pendulum", args=[L,g])

    plot_ode_solution(results, [r'$\theta$', r'$\omega$'], "exercise_2b.png")


def plot_energy(results: PendulumResults, filename: Optional[str] = None) -> None:
    fig, ax = plt.subplots()
    #Set style, font and layout
    plt.style.use('seaborn')
    plt.rc('text', usetex=True)
    plt.rc('font', family='DejaVu Sans')
    
    ax.set_xlabel("Time", fontsize=20)
    ax.set_ylabel("Energy", fontsize=20)
    ax.tick_params(axis='both', which='major', labelsize=15)

    #Do plotting
    state_labels = ["potential energy", "kinetic energy", "total energy"]
    solutions = [results.potential_energy,
                 results.kinetic_energy,
                 results.total_energy]
    
    for i, label in enumerate(state_labels):
        ax.plot(results.time, solutions[i], label = label)

    #formatting and saving
    ax.legend(fontsize=15)
    fig.tight_layout()
    if filename == None:
        plt.show()
    else:
        here = os.path.abspath(filename)
        print(f'Saving plot: {here}')
        fig.savefig(here)

def exercise_2g() -> None:
    u0 = np.array([np.pi/6, 0.35])
    T = 10.
    dt = 0.001
    L = 1
    g = 9.81

    model = DampenedPendulum(u0[0], u0[1])
    results = model.solve(u0, T, dt, model="Pendulum", args=[L,g])

    plot_energy(results)

def exercise_2h():
    u0 = np.array([np.pi/6, 0.35])
    T = 10.
    dt = 0.001
    L = 1
    g = 9.81
    B = 1

    model = DampenedPendulum(u0[0], u0[1])
    results = model.solve(u0, T, dt, model="Pendulum", args=[L,g])
    fname = "energy_damped.png"
    plot_energy(results, fname)

if __name__=="__main__":
    # exercise_2b()
    # exercise_2g()
    exercise_2h()