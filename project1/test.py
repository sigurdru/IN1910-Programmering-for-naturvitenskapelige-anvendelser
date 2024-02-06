"""
THIS FILE IS JUST FOR PERSONAL TESTING
"""

import abc
import numpy as np

# class BaseMatrix:
#     def __init__(self, data: np.ndarray) -> None:
#         self._data = data

#     def __str__(self) -> str:
#         return str(self._data)

#     def __repr__(self) -> str:
#         return f"{type(self).__name__}(data={self._data})"

#     def mul(self, x: np.ndarray) -> np.ndarray:
#         raise NotImplementedError

#     def solve(self, b: np.ndarray) -> np.ndarray:
#         raise NotImplementedError

class BaseMatrix(abc.ABC):
    def __init__(self, data: np.ndarray) -> None:
        self._data = data

    def __str__(self) -> str:
        return str(self._data)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(data={self._data})"

    @abc.abstractmethod
    def mul(self, x: np.ndarray) -> np.ndarray:
        pass

    @abc.abstractmethod
    def solve(self, b: np.ndarray) -> np.ndarray:
        pass

class Matrix(BaseMatrix):
    def mul(self, x):
        return np.matmul(self._data, x)

    def solve(self, b):
        return np.matmul(np.linalg.inv(self._data), b)
    

if __name__=="__main__":
    values = np.array([[i + j for i in range(1, 4)] for j in range(1, 4)])
    A = Matrix(values)
    print(A)

    x = np.array([1, 0, 0])
    b = A.mul(x)

    print(b)
