#include"linked_array_list.h"

ArrayListNode::ArrayListNode(std::vector<int> values, ArrayListNode *next, ArrayListNode *prev)
    : value_(std::make_unique<ArrayList>(values)), next_(next), previous_(prev)
{}

LinkedArrayList::LinkedArrayList()
{}

/**
 * @brief Destroy the Linked Array List object
 * 
 */
LinkedArrayList::~LinkedArrayList()
{
    ArrayListNode *current = head_;
    ArrayListNode *next = nullptr;
    // Move node until we are at the last element
    while (current != nullptr)
    {
        next = current->next_;
        delete current;
        current = next;
    }
}

/**
 * @brief Overload of operator []. Should test out of bounds and stuff like that
 *        but I can't be bothered at the moment.
 * 
 * @param index 
 * @return std::unique_ptr<ArrayList>& 
 */
std::unique_ptr<ArrayList> &LinkedArrayList::operator[](int index)
{
    ArrayListNode *current = tail_;
    int current_index = size_ - 1;
    while (current_index > index)
    {
        current = current->previous_;
        current_index--;
    }
    return current->value_;
}

/**
 * @brief Print content
 * 
 */
void LinkedArrayList::print()
{
    std::cout << "[\n";
    if (head_ != nullptr)
    {
        ArrayListNode *current = head_;
        while (current->next_ != nullptr)
        {
            current->value_->print();
            current = current->next_;
        }
        current->value_->print();
    }
    std::cout << "]\n";
}


/**
 * @brief Append functionality
 * 
 * @param values 
 */
void LinkedArrayList::append(std::vector<int> values)
{
    if (head_ == nullptr && tail_ == nullptr)
    {
        tail_ = new ArrayListNode{values, nullptr, nullptr};
        head_ = tail_;
    }
    else
    {
        tail_ = new ArrayListNode{values, nullptr, tail_};
        tail_->previous_->next_ = tail_;
    }
    size_++;
}

int main()
{
    ArrayListNode node({1, 2, 3}, nullptr, nullptr);
    node.value_->print();

    LinkedArrayList lal{}; // Create an empty LinkedArrayList
    lal.append({1, 2});    // Append first list
    lal.append({4, 5, 6}); // Append a second list
    lal.print();           // Print the entire LinkedArrayList
    lal[0]->append(42);    // Append the number 42 to the first ArrayList
    lal.print();           // Print the entire LinkedArrayList again

    return 0;
}