#include <cassert>
#include <iostream>

#include "linked_list.cpp"
int number_of_tests_done = 0;

void test_empty_list_has_zero_length()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test that empty list has length zero";
    LinkedList ll{};
    assert(ll.length() == 0);
    std::cout << " - Success!\n";
}

void test_push_front()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test push functionality: ";
    LinkedList ll{};
    ll.push_front(3);
    ll.push_front(2);
    ll.push_front(1);
    ll.print();
    std::cout << " - should display 1, 2, 3 in a list!\n";
}

void test_append()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test append functionality:\n";
    LinkedList ll{};
    ll.append(1);
    ll.append(2);
    ll.append(3);
    ll.print();
    ll.print_reversed();
    std::cout << " - should display 1, 2, 3 in a list!\n";
}

void test_vector_constructor()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test vector constructor functionality ";
    LinkedList ll{{1, 2, 3}};
    assert(ll[0] == 1);
    assert(ll[1] == 2);
    assert(ll[2] == 3);
    std::cout << " - Success!\n";
}

void test_index_operator()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test index operator functionality ";
    LinkedList ll{{1, 2, 3}};
    assert(ll[0] == 1);
    assert(ll[1] == 2);
    assert(ll[2] == 3);
    std::cout << " - Success!\n";
}

void test_insert()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test insert functionality ";
    LinkedList ll{{1, 2, 3}};
    ll.insert(-1, 3);
    assert(ll[0] == 1);
    assert(ll[1] == 2);
    assert(ll[2] == 3);
    assert(ll[3] == -1);
    std::cout << " - Success!\n";
}

void test_remove()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test remove functionality ";
    LinkedList ll{{1, 2, 3}};
    ll.remove(1);
    assert(ll[0] == 1);
    assert(ll[1] == 3);
    std::cout << " - Success!\n";
}

void test_pop_at_index()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test pop at index functionality ";
    LinkedList ll{{1, 2, 3}};
    int val = ll.pop(1);
    assert(val == 2);
    assert(ll[0] == 1);
    assert(ll[1] == 3);
    std::cout << " - Success!\n";
}

void test_pop()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test pop functionality ";
    LinkedList ll{{1, 2, 3}};
    int val = ll.pop();
    assert(val == 3);
    assert(ll[0] == 1);
    assert(ll[1] == 2);
    std::cout << " - Success!\n";
}

void test_min()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test min functionality ";
    LinkedList ll{{-1, 2, 3}};
    int val = ll.min();
    assert(val == -1);
    std::cout << " - Success!\n";
}

void test_max()
{
    number_of_tests_done++;
    std::cout << number_of_tests_done << ". Test max functionality ";
    LinkedList ll{{-1, 2, 3}};
    int val = ll.max();
    assert(val == 3);
    std::cout << " - Success!\n";
}


int main()
{
    test_empty_list_has_zero_length();
    test_push_front();
    test_append();
    test_vector_constructor();
    test_index_operator();
    test_insert();
    test_remove();
    test_pop_at_index();
    test_pop();
    test_min();
    test_max();
    return 0;
}