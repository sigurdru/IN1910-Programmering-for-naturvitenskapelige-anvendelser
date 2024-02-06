from double_pendulum import DoublePendulum
import pytest
import numpy as np

def test_solve_pendulum_ode_with_zero_ic():
    """
    Here we test both the coordinates and derivatives,
    hence we have not function test_derivatives_at_rest_is_zero().
    """
    u0 = np.array([0., 0., 0., 0.])

    T = 10.
    dt = 0.001

    model = DoublePendulum(u0[0], u0[1], None, None)
    results = model.solve(u0, T, dt)
    assert not results.solution.any()

def test_solve_double_pendulum_function_zero_ic():
    u0 = np.array([0., 0., 0., 0.])

    L1 = 1
    L2 = 1
    g = 9.81
    T = 10.
    dt = 0.001

    model = DoublePendulum(u0[0], u0[1], None, None)
    results = model.solve(u0, T, dt, model="DoublePendulum", args=[L1, L2, g])
    solution_x1 = results.x1
    solution_x2 = results.x2
    solution_y1 = results.y1
    solution_y2 = results.y2
    solution_y1_shifted = solution_y1 + L1
    solution_y2_shifted = solution_y2 + L1 + L2

    assert not solution_x1.any()
    assert not solution_x2.any()
    assert not solution_y1_shifted.any()
    assert not solution_y2_shifted.any()
    


@pytest.mark.parametrize(
    "theta1, theta2, expected",
    [
        (0, 0, 0),
        (0, 0.5, 3.386187037),
        (0.5, 0, -7.678514423),
        (0.5, 0.5, -4.703164534),
    ],
)
def test_domega1_dt(theta1, theta2, expected):
    model = DoublePendulum(theta1, theta2, None, None)
    t = 0
    y = (theta1, 0.25, theta2, 0.15)
    dtheta1_dt, domega1_dt, _, _ = model(t, y)
    assert np.isclose(dtheta1_dt, 0.25)
    assert np.isclose(domega1_dt, expected)


@pytest.mark.parametrize(
    "theta1, theta2, expected",
    [
        (0, 0, 0.0),
        (0, 0.5, -7.704787325),
        (0.5, 0, 6.768494455),
        (0.5, 0.5, 0.0),
    ],
)
def test_domega2_dt(theta1, theta2, expected):
    model = DoublePendulum(theta1, theta2, None, None)
    t = 0
    y = (theta1, 0.25, theta2, 0.15)
    _, _, dtheta2_dt, domega2_dt = model(t, y)
    assert np.isclose(dtheta2_dt, 0.15)
    assert np.isclose(domega2_dt, expected)

if __name__ == "__main__":
    test_solve_double_pendulum_function_zero_ic()
