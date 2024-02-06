#include <cassert>
#include <iostream>

#include "array_list.cpp"

std::size_t number_of_tests_done = 0;

/**
 * @brief Test that an empty array list has length zero
 *
 */
void test_empty_array_has_length_zero()
{
    number_of_tests_done++;
    ArrayList a{};
    std::cout << number_of_tests_done << ". Test that empty array has length zero";
    assert(a.length() == 0);
    std::cout << " - Success!\n";
}

void test_array_with_two_elements_appended_has_length_two()
{
    number_of_tests_done++;
    ArrayList a{};
    int element0 = 1;
    int element1 = 2;
    std::cout << number_of_tests_done << ". Test that empty array has length two";
    a.append(element0);
    a.append(element1);
    assert(a.length() == 2);
    std::cout << " - Success!\n";
}

void test_print()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test print functionality: ";
    ArrayList a{};
    a.append(1);
    a.append(2);
    a.append(3);
    a.print();
    std::cout << " - should display 1, 2, 3 in an array!\n";
}

void test_indexing_operator()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test overloading of the indexing operator";
    ArrayList a{};
    a.append(1);
    a.append(2);
    a.append(3);
    assert(a[2] == 3);
    a[2] = a[1];
    assert(a[2] == 2);
    std::cout << " - Success!\n";
}

void test_vector_constructor()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test vector constructor";
    ArrayList primes({2, 3});
    assert(primes[0] == 2);
    assert(primes[1] == 3);
    std::cout << " - Success!\n";
}

void test_insert()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test insert";
    ArrayList a{{0, 1}};
    assert(a.length() == 2);
    a.insert(42, 0);
    assert(a.length() == 3);
    assert(a[0] == 42);
    assert(a[1] == 0);
    assert(a[2] == 1);
    a.insert(43, 1);
    assert(a.length() == 4);
    assert(a[0] == 42);
    assert(a[1] == 43);
    assert(a[2] == 0);
    assert(a[3] == 1);
    a.insert(44, 4);
    assert(a.length() == 5);
    assert(a[0] == 42);
    assert(a[1] == 43);
    assert(a[2] == 0);
    assert(a[3] == 1);
    assert(a[4] == 44);
    std::cout << " - Success!\n";
}

void test_remove()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test remove";
    ArrayList a{{42, 0, 1}};
    assert(a.length() == 3);
    assert(a[0] == 42);
    assert(a[1] == 0);
    assert(a[2] == 1);
    a.remove(0);
    assert(a[0] == 0);
    assert(a[1] == 1);
    std::cout << " - Success!\n";
}

void test_pop_at_index()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test pop at index";
    ArrayList a{{42, 0, 1}};
    assert(a.length() == 3);
    assert(a[0] == 42);
    assert(a[1] == 0);
    assert(a[2] == 1);
    int val = a.pop(1);
    assert(a[0] == 42);
    assert(a[1] == 1);
    assert(val == 0);
    std::cout << " - Success!\n";
}

void test_pop()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test pop";
    ArrayList a{{42, 0, 1}};
    assert(a.length() == 3);
    assert(a[0] == 42);
    assert(a[1] == 0);
    assert(a[2] == 1);
    int val = a.pop();
    assert(a[0] == 42);
    assert(a[1] == 0);
    assert(val == 1);
    std::cout << " - Success!\n";
}

void test_shrink_to_fit()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test shirnk to fit";
    ArrayList a;
    for (int i = 0; i < 25; i++)
    {
        a.append(0);
    }
    assert(a.length() == 25);
    assert(a.capacity() == 32);
    for (int i = 0; i<18; i++)
    {
        a.pop();
    }
    assert(a.length() == 7);
    assert(a.capacity() == 8);
    
    std::cout << " - Success!\n";
}

void test_argmin()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test argmin";
    ArrayList a{{42, 0, -1}};
    assert(a.argmin() == 2);
    std::cout << " - Success!\n";
}

void test_argmax()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test argmax";
    ArrayList a{{42, 0, -1}};
    assert(a.argmax() == 0);
    std::cout << " - Success!\n";
}

void test_min()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test min";
    ArrayList a{{42, 0, -1}};
    assert(a.min() == -1);
    std::cout << " - Success!\n";
}

void test_max()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test max";
    ArrayList a{{42, 0, -1}};
    assert(a.max() == 42);
    std::cout << " - Success!\n";
}

void test_count()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test count";
    ArrayList a{{42, 0, 0}};
    assert(a.count(0) == 2);
    std::cout << " - Success!\n";
}

int main()
{
    test_empty_array_has_length_zero();
    test_array_with_two_elements_appended_has_length_two();
    test_print();
    test_indexing_operator();
    test_vector_constructor();
    test_insert();
    test_remove();
    test_pop_at_index();
    test_pop();
    test_shrink_to_fit();
    test_argmin();
    test_argmax();
    test_min();
    test_max();
    test_count();
}