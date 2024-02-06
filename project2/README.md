# H23_project2_sigurdru
Third project in IN1910 (sigurdru@mail.uio.no). I have completed all exercises, and they run as expected.
- Repo url : https://github.uio.no/IN1910/H23_project2_sigurdru

## How to run the code
```
# To compile the code use the Makefile, e.g:
make linked_list

# To run the code run e.g. the command:
./linked_list
```

## Exercise 3a
* Get element $i$ by index
    + Linked array $\mathcal O (n)$: Worst case we have to look through the entire array to get an item.
    + Linked list $\mathcal O (n)$: Again, worst case we should only have to look through half of the list. The factor of one-half is dropped because of big O convention.

* Insert at front
    + Linked array $\mathcal O (1)$: Fixed number of operations no matter the size. The only issue is the resize command, which after a quick google should also be $\mathcal O (1)$.
    + Linked list $\mathcal O (1)$: Same here, without the rescaling issue.

* Insert at back (aka append)
    + Linked array $\mathcal O (n)$: Since we have to move each element in the list.
    + Linked list $\mathcal O (1)$: Fixed number of operations.

* Insert into middle of list
    + Linked array $\mathcal O (n)$: Same as previous, however we have a factor of one-half which is not included in big O notation.
    + Linked list $\mathcal O (n)$: We would have to move into the middle of the array.

* Remove element from front
    + Linked array $\mathcal O (n)$: Since we have to shift the entire array.
    + Linked list $\mathcal O (1)$: Fixed number of operations.

* Remove element from back
    + Linked array $\mathcal O (1)$: We don't have to shift any values, hence this becomes a constant number of operations.
    + Linked list $\mathcal O (1)$: Since I have an if test that checks if I should go from the front or back, this is a constant number of operations.

* Remove element from middle
    + Linked array $\mathcal O (n)$: Here we would have to shift the values.
    + Linked list $\mathcal O (n)$: We have to move to the middle.

* Print
    + Linked array $\mathcal O (n)$: Here the array would be faster, however they still both scale by $n$.
    + Linked list $\mathcal O (n)$.