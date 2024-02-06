from ode import ODEModel
from typing import Optional
import numpy as np
from dataclasses import dataclass

@dataclass
class DoublePendulumResults:
    time: np.ndarray
    solution: np.ndarray
    L1: float
    L2: float
    g: float

    @property
    def num_states(self) -> int:
        return len(self.solution)
    
    @property
    def num_timepoints(self) -> int:
        return len(self.solution[0])
    
    @property
    def theta1(self) -> np.ndarray:
        return self.solution[0]

    @property
    def omega1(self) -> np.ndarray:
        return self.solution[1]


    @property
    def theta2(self) -> np.ndarray:
        return self.solution[2]

    @property
    def omega2(self) -> np.ndarray:
        return self.solution[3]

    @property
    def x1(self) -> np.ndarray:
        return self.L1 * np.sin(self.theta1)

    @property
    def x2(self) -> np.ndarray:
        return self.x1 + self.L2 * np.sin(self.theta2)

    @property
    def y1(self) -> np.ndarray:
        return -self.L1 * np.cos(self.theta1)
    
    @property
    def y2(self) -> np.ndarray:
        return self.y1 - self.L2 * np.cos(self.theta2)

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
    
    @property
    def potential_energy(self) -> np.ndarray:
        P1 = self.g * (self.y1 + self.L1)
        P2 = self.g * (self.y2 + self.L1 + self.L2)
        return P1 + P2
    
    @property
    def vx1(self) -> np.ndarray:
        return np.gradient(self.x1, self.time)

    @property
    def vy1(self) -> np.ndarray:
        return np.gradient(self.y1, self.time)

    @property
    def vx2(self) -> np.ndarray:
        return np.gradient(self.x2, self.time)

    @property
    def vy2(self) -> np.ndarray:
        return np.gradient(self.y2, self.time)

    @property
    def kinetic_energy(self) -> np.ndarray:
        K1 = 0.5 * (self.vx1**2 + self.vy1**2)
        K2 = 0.5 * (self.vx2**2 + self.vy2**2)
        return K1 + K2
    
    @property
    def total_energy(self) -> np.ndarray:
        return self.kinetic_energy + self.potential_energy


class DoublePendulum(ODEModel):
    def __init__(self, 
                 theta1: float, 
                 theta2: float, 
                 omega1: float, 
                 omega2: float, 
                 L1: Optional[float] = 1, 
                 L2: Optional[float] = 1, 
                 g: Optional[float] = 9.81) -> None:
        self.theta1 = theta1
        self.theta2 = theta2
        self.omega1 = omega1
        self.omega2 = omega2
        self.L1 = L1
        self.L2 = L2
        self.g = g
        self._num_states = 4

    def __call__(self, t: float, u: np.ndarray) -> np.ndarray:
        theta1, omega1, theta2, omega2 = u
        delta_theta = theta2 - theta1
        dtheta1_dt = omega1
        dtheta2_dt = omega2
        domega1_dt = (self.L1 * omega1**2 * np.sin(delta_theta) * np.cos(delta_theta) \
                   + self.g * np.sin(theta2) * np.cos(delta_theta) \
                   + self.L2 * omega2**2 * np.sin(delta_theta) \
                   - 2 * self.g * np.sin(theta1)) \
                   / ( 2 * self.L1 - self.L1 * np.cos(delta_theta)**2)

        domega2_dt = (-self.L2 * omega2**2 * np.sin(delta_theta) * np.cos(delta_theta) \
                   + 2 * self.g * np.sin(theta1) * np.cos(delta_theta) \
                   - 2 * self.L1 * omega1**2 * np.sin(delta_theta) \
                   - 2 * self.g * np.sin(theta2)) \
                   / ( 2 * self.L2 - self.L2 * np.cos(delta_theta)**2)
        return np.array([dtheta1_dt, domega1_dt, dtheta2_dt, domega2_dt])

    @property
    def num_states(self):
        return self._num_states

def exercise_3d() -> None:
    from pendulum import plot_energy
    u0 = np.array([np.pi/6, 0.35, 0, 0])
    T = 10.
    dt = 0.01
    L1 = 1
    L2 = 1
    g = 9.81


    model = DoublePendulum(u0[0], u0[1], u0[2], u0[3])
    results = model.solve(u0, T, dt, method="Radau", model="DoublePendulum", args=[L1, L2, g])
    fname = "energy_double.png"
    plot_energy(results, fname)
    # plot_energy(results)


if __name__ == "__main__":
    exercise_3d()