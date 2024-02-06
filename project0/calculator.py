from math import sqrt

def add(x: float, y: float) -> float:
    return (x + y)

def divide(x: float, y:float) -> float:
    if y==0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return (x/y)

def factorial(n: int) -> int:
    if n == 0:
        return 1
    elif type(n) != int:
        raise TypeError("The number must be an integer.")
    elif n>0:
        var = n
        for i in range(1,n):
            var *= i
        return var
    else:
        raise ValueError("The number has to be a positive integer.")

def sin(x: float, N = 20) -> float:
    var = 0
    for n in range(N+1):
        var += divide((-1)**n*x**(2*n + 1), factorial(2*n + 1))
    return var

def mean(numbers: list) -> float:
    var = 0
    N = 0
    for num in numbers:
        var += num
        N += 1
    return var/N
        
def var(numbers: list) -> float:
    N = 0
    var = 0
    this_mean = mean(numbers)
    for num in numbers:
        N+=1
        var += (num - this_mean)**2
    return sqrt(1/N*var)