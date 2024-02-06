"""
In this file we create a general ODE solver class.
"""
#General imports
import abc
import os
import matplotlib.pyplot as plt
import numpy as np
from typing import NamedTuple, Optional, List
from scipy.integrate import solve_ivp

class InvalidInitialConditionError(RuntimeError):
    pass

class ODEResult(NamedTuple):
    time: np.ndarray
    solution: np.ndarray

    @property
    def num_states(self) -> int:
        return len(self.solution)

    @property
    def num_timepoints(self) -> int:
        return len(self.solution[0])


class ODEModel(abc.ABC):
    @abc.abstractmethod
    def __call__(self, t: float, u: np.ndarray) -> np.ndarray:
        pass

    def test_initial_value(self, u0) -> None:
        if not (type(u0) == np.ndarray and len(u0) == self.num_states):
            raise InvalidInitialConditionError(
                "Make sure u0 is a numpy array whose length is equal to the number of states for the ODE model")

    def _create_result(self, solution, model="Standard", args = None) -> ODEResult:
        if model=="Standard":
            return ODEResult(time=solution.t, solution=solution.y)
        if model=="Pendulum":
            from pendulum import PendulumResults
            return PendulumResults(time=solution.t, solution=solution.y, L=args[0], g=args[1])
        if model=="DoublePendulum":
            from double_pendulum import DoublePendulumResults
            return DoublePendulumResults(time=solution.t, solution=solution.y, L1=args[0], L2=args[1], g=args[2])

    def solve(self, u0: np.ndarray, T: float, dt: float, method: str = "RK45", model = "Standard", args=None) -> ODEResult:
        self.test_initial_value(u0)
        nt = int(T/dt)
        t_array = np.linspace(0, T, nt)
        solution = solve_ivp(self.__call__, [0, T], u0, method=method, t_eval=t_array)
        if (model == "DoublePendulum"):
            result = self._create_result(solution, model, args)
        elif (model == "Pendulum"):
            result = self._create_result(solution, model, args)
        elif (model == "Standard"):
            result = self._create_result(solution)
        else:
            raise ValueError("Not a valid method!")
        return result


def plot_ode_solution(
    results: ODEResult,
    state_labels: Optional[List[str]] = None,
    filename: Optional[str] = None,
    title: Optional[str] = r'ODE PLOT',
    xlabel: Optional[str] = r'$t$',
    ylabel: Optional[str] = r'solutions'
) -> None:
    fig, ax = plt.subplots()
    #Set style, font and layout
    plt.style.use('seaborn')
    plt.rc('text', usetex=True)
    plt.rc('font', family='DejaVu Sans')
    
    ax.set_xlabel(xlabel, fontsize=20)
    ax.set_ylabel(ylabel, fontsize=20)
    ax.set_title(title, fontsize=20)
    ax.tick_params(axis='both', which='major', labelsize=15)

    #Do plotting
    for i, label in enumerate(state_labels):
        ax.plot(results.time, results.solution[i], label = label)

    #formatting and saving
    ax.legend(fontsize=15)
    fig.tight_layout()
    if filename == None:
        plt.show()
    else:
        here = os.path.abspath(filename)
        print(f'Saving plot: {here}')
        fig.savefig(here)


if __name__ == "__main__":
    model = ODEModel
    results = ODEResult(time=np.array([0, 1, 2]), solution=np.zeros((2, 3)))
    print(np.shape(results.solution))
    print(results.num_states)
    print(results.num_timepoints)