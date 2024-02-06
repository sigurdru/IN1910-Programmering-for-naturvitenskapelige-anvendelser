"""
In This file we solve exponentional decay:

du/dt = -a*u.
"""
#Importing my packages
from ode import ODEModel, plot_ode_solution

#Importing standard packages
import sys
import numpy as np
import matplotlib.pyplot as plt

# sys.exit()

class ExponentialDecay(ODEModel):
    def __init__(self, a) -> None:
        self.a = a
        self._num_states = 1

    def __call__(self, t: float, u: np.ndarray) -> np.ndarray:
        """
        This function returns the derivative of u: dudt.
        """
        dudt = -self._a*u
        return dudt

    @property
    def a(self):
        return self._a

    @a.setter
    def a(self, a):
        if not isinstance(a, (float, int)):
            raise TypeError("The decay parameter a must be a scalar.")
        if a <= 0:
            raise ValueError("The decay parameter a must be positive.")
        self._a = a

    @property
    def num_states(self) -> int:
        return self._num_states
    
if __name__=="__main__":
    from scipy.integrate import solve_ivp
    a = 0.4
    t_start = 0
    t_stop = 10
    dt = 0.01
    nt_datapoints = int((t_stop-t_start)/dt)
    u0_array = np.array([1])
    t_array = np.linspace(t_start, t_stop, nt_datapoints)
    
    model = ExponentialDecay(a)
    results = model.solve(u0_array, t_stop, dt)
    solution = results.solution[0]

    plot_ode_solution(
        results=results, state_labels=["u"], filename="exponential_decay.png"
    )

    # results = solve_ivp(model, [t_start, t_stop], u0_array, method='RK45', t_eval=t_array)
    # solution = results.y[0]
    # print(results2.time[0])
    # plt.plot(solution)
    # plt.plot(solution2)

    # plt.plot(u0_array)
    # plt.show()

    # print(model.num_states)