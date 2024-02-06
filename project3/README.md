# H23_project3_sigurdru
Fourth project in IN1910 (sigurdru@mail.uio.no). I have completed all exercises, and they run as expected.
- Repo url : https://github.uio.no/IN1910/H23_project3_sigurdru

Installing the labyrinth package did not work for me...

## How to run the code
```
#To run the tests:
python3 -m pytest
#To run the animation code that is inside the if __name__ == "__main__" block:
python3 maze_walker.py
#Note that the animation with 100 000 walkers is commented out, since it takes a long while to run.
#The code that does the timing can be found in the timing.py and is run by:
python3 timing.py
```


## Exercise 1c
Mean displacement at time step $n = 500$ is given by

$\langle x_n \rangle = -0.399,$

while the RMS is given by

$\sqrt{\langle x_n^2 \rangle} =  18.6.$

## Exercise 1d
By running the the code `walk_1D.py` we get a plot of the calculated mean and RMS as the population size increases. We observe that the mean and RMS approaches the theoretical mean and RMS as the population size increases.

## Exercise 2c
Since $x_n$ and $y_n$ are independent and act exactly as in the one-dimensional case, we get that

$\langle \mathbf{r}_n \rangle = (\langle x_n \rangle, \langle y_n \rangle ) = (0, 0).$

Similarly for the RMS, we have that

$\sqrt{ \langle |\mathbf{r}_n^2| \rangle }=\sqrt{ \langle x_n^2 \rangle + \langle y_n^2 \rangle } = \sqrt{4n/3}.$

The factor of $4/3$ comes from the fact that we stand still $1/3$ of the time.

## Exercise 2d
The last position is symmetrically distributed around the origin. Therefore it coincides with the total average position being zero.

## Exercise 3h
Numer of finishers = 4765
![_](3h.png)

The Figure does not seem that normally distributed. I do not have an immediate reason for this. 

## Exercise 4a
![_](4a.png)

The figure seems to indicate a time complexity of $\mathcal{O}(n^2)$ per step. If this is the case, for all of the walkers, the time complexity is $\mathcal{O}(n^3)$.

## Exercise 4b
Output from pstats:
```
Wed Nov 15 20:02:09 2023    maze.cprof

         2405695 function calls (2393919 primitive calls) in 8.089 seconds

   Ordered by: internal time
   List reduced from 2760 to 10 due to restriction <10>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     5000    4.456    0.001    6.992    0.001 maze_walker.py:64(move)
     5000    1.397    0.000    1.836    0.000 maze_walker.py:39(_remove_illegal)
     5000    0.636    0.000    0.698    0.000 {method 'integers' of 'numpy.random._generator.Generator' objects}
10481/10231    0.438    0.000    0.493    0.000 {built-in method numpy.core._multiarray_umath.implement_array_function}
    32048    0.212    0.000    0.336    0.000 /usr/lib/python3.10/inspect.py:744(cleandoc)
     8613    0.050    0.000    0.135    0.000 /usr/lib/python3.10/inspect.py:2280(_signature_from_function)
      273    0.044    0.000    0.044    0.000 {built-in method marshal.loads}
8756/8720    0.031    0.000    0.190    0.000 /usr/lib/python3.10/inspect.py:2375(_signature_from_callable)
508588/507295    0.031    0.000    0.031    0.000 {built-in method builtins.len}
   196289    0.027    0.000    0.027    0.000 {built-in method builtins.min}


Wed Nov 15 20:02:09 2023    maze.cprof

         2405695 function calls (2393919 primitive calls) in 8.089 seconds
```
Tottime is the total time spent in the function only, while cumtime is the total time spent in the function with all functions that this function called. They would be the same if a function never called any other function.

We can see that the move function spends around 6.992 seconds, where _remove_illigal is about 1.397 seconds of that. Because of this, optimizing the move function and _remove_illegal would be my go-to method. Here I would look for ways to optimize the code by e.g. vectorization and timing different lines of code. I have already optimized it a little bit by removing a np.all call that took up a lot of time. However, there is still lots of optimization that I have not had time to do.


