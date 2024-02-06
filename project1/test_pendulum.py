from pendulum import Pendulum
import numpy as np

def test_caller():
    L = 1.42
    omega = 0.35
    theta = np.pi/6
    g = 9.81
    answer_dtheta_dt = omega
    answer_domega_dt = -g*np.sin(theta)/L

    model = Pendulum(theta, omega, L=L, g=g)
    u_to_be_tested = model(None, np.array([theta, omega]))

    assert abs(u_to_be_tested[0] - answer_dtheta_dt) < 1e-12
    assert abs(u_to_be_tested[1] - answer_domega_dt) < 1e-12

def test_solve_pendulum_ode_with_zero_ic():
    u0 = np.array([0., 0.])

    T = 10.
    dt = 0.001
    L=1

    model = Pendulum(u0[0], u0[1], L=L)
    results = model.solve(u0, T, dt, model="Pendulum", args=[L,None])
    solution_x = results.x
    solution_y_shifted = results.y + L
    assert not results.solution.any()
    assert not solution_x.any()
    assert not solution_y_shifted.any()



if __name__ == "__main__":
    test_solve_pendulum_ode_with_zero_ic()