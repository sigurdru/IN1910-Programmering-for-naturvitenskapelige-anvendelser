"""
In this file we test the exponential decay class.
"""
#Importing general packages
import pytest
import numpy as np
from pathlib import Path
#Importing files made by me
from exp_decay import ExponentialDecay
from ode import InvalidInitialConditionError, ODEResult, plot_ode_solution

def test_rhs():
    """
    This function tests the Right Hand Side (RHS) of the ode solver ExponentialDecay.
    """
    t = None
    u = np.array([3.2])
    a = 0.4
    dudt = np.array([-1.28])
    model = ExponentialDecay(a)
    dudt_model = model(t, u)
    assert abs(dudt[0] - dudt_model[0]) < 1e-12

def test_negative_decay_raises_ValueError_constructor():
    """
    We test that we cannot initialize the class ExponentialDecay with negative values.
    """
    with pytest.raises(ValueError):
        ExponentialDecay(-1)

def test_num_states():
    """
    Here we test the num_states function of the ODEModel class
    """
    model = ExponentialDecay(1)
    assert model.num_states == 1

    with pytest.raises(AttributeError):
        model.num_states = 2

@pytest.mark.parametrize("u0",
                         [([1]), (np.array([1,2]))])
def test_solve_with_different_number_of_initial_states(u0):
    """
    Testing that the provided initial guess u0 is a numpy array 
    whose length is equal to the number of states for the ODE model
    """
    model = ExponentialDecay(1)
    with pytest.raises(InvalidInitialConditionError):
        model.solve(u0, 1, 1)


@pytest.mark.parametrize("a, u0, T, dt",
                         [(1, 10, 3, 0.1), (2, -2, 10, 0.1), (3, 100, 100, 0.02)])
def test_solve_time(a, u0, T, dt):
    model = ExponentialDecay(a)
    result = model.solve(np.array([u0]), T, dt)
    assert abs(result.time[0]) < 1e-12, "The initial time should be zero!"

@pytest.mark.parametrize("a, u0, T, dt",
                         [(1, 10, 3, 0.1), (2, -2, 10, 0.1), (3, 100, 100, 0.02)])
def test_solve_solution(a, u0, T, dt):
    model = ExponentialDecay(a)
    result = model.solve(np.array([u0]), T, dt)
    u = result.solution
    t = np.linspace(0, T, int(T/dt))
    u_exact = u0*np.exp(-a*t)
    relative_error = np.linalg.norm(u - u_exact) / np.linalg.norm(u_exact)
    assert abs(relative_error) < 0.01

def test_ODEResults():
    results = ODEResult(time=np.array([0, 1, 2]), solution=np.zeros((2, 3)))
    assert results.num_states == 2
    assert results.num_timepoints == 3

def function_that_creates_a_file(filename):
    # Create filename
    results = ODEResult(time=np.array([0, 1, 2]), solution=np.zeros((2, 3)))
    plot_ode_solution(results=results, state_labels=["test"], filename=filename)

def test_function_that_creates_a_file():
    # Check if the file already exists and delete if necessary
    filename = Path("test_plot.png")
    if filename.is_file():
        filename.unlink()

    # Call the function we are testing
    function_that_creates_a_file(filename)

    # Check that the file has now been created, then delete it
    assert filename.is_file()
    filename.unlink()