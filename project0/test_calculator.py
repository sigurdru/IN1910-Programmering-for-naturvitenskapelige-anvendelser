from calculator import *
import pytest
from math import pi, sqrt

def test_add():
    assert add(1, 2) == 3, "Did not say 1+2 = 3!"

def test_add_float():
    assert abs(add(0.1, 0.2) - 0.3) < 1e-12, "0.1 + 0.2 is not 0.3 within tol."

@pytest.mark.parametrize("x,y,expected", 
                         [(1, 2, 3), (0.1, 0.2, 0.3), (400, 20, 420)])
def test_add_parameterized(x,y, expected):
    assert abs(add(x,y) - expected) < 1e-12

@pytest.mark.parametrize("x,y,expected", 
                         [(1, 2, 0.5), (0.2, 0.1, 2), (400, 20, 20)])
def test_divide(x,y, expected):
    assert abs(divide(x,y) - expected) < 1e-12

@pytest.mark.parametrize("n,expected", 
                         [(0, 1), (1, 1), (5, 120)])
def test_factorial(n, expected):
    assert abs(factorial(n) - expected) < 1e-12

@pytest.mark.parametrize("x,expected", 
                         [(0, 0), (pi/4, 1/sqrt(2)), (pi/2, 1), (3*pi/2, -1)])
def test_sin(x, expected):
    assert abs(sin(x) - expected) < 1e-12

@pytest.mark.parametrize("numbers,expected", 
                         [([2,2], 2), ([1,2,3], 2), ([1], 1)])
def test_mean(numbers, expected):
    assert abs(mean(numbers) - expected) < 1e-12

@pytest.mark.parametrize("numbers,expected", 
                         [([1,1,1], 0), ([-1,1], 1), ([1], 0)])
def test_var(numbers, expected):
    assert abs(var(numbers) - expected) < 1e-12

def test_factorial_raises_ValueError_for_negatives():
    with pytest.raises(ValueError):
        factorial(-1)

def test_factoriall_raises_TypeError_for_fraction():
    with pytest.raises(TypeError):
        factorial(1/3)

def test_divide_raises_ZeroDivisionError():
    with pytest.raises(ZeroDivisionError):
        divide(1,0)