#include <iostream>
#include <stdexcept>
#include <vector>

struct Node
{
    int value;
    Node *next = nullptr;
    Node *previous = nullptr;
};

class LinkedList
{
  private:
    Node *head = nullptr;
    Node *tail = nullptr;
    int _size = 0;

    /**
     * @brief Check wheter the given index if out of
     * bound and throw a range error if it is
     *
     * @param index The index to be checked
     */
    void check_index_out_of_bounds(const int index) const
    {
        if ((index < 0) || (index >= length()))
            throw std::range_error("Index out of bounds");
    }

    /**
     * @brief fetch_node_from_tail
     *
     * @param index
     * @return Node*
     */
    Node* fetch_node_from_tail(const int index) const
    {
        Node *current = tail;
        int current_index = _size - 1;
        while (current_index > index)
        {
            current = current->previous;
            current_index--;
        }
        return current;
    }

    /**
     * @brief fetch_node_from_head
     *
     * @param index
     * @return Node*
     */
    Node *fetch_node_from_head(const int index) const
    {
        Node *current = head;
        int current_index = 0;
        while (current_index < index)
        {
            current = current->next;
            current_index++;
        }
        return current;
    }

    /**
     * @brief fetch_node_at_index
     *
     * @param index
     * @return Node*
     */
    Node *fetch_node_at_index(const int index) const
    {
        if (index > _size / 2)
        {
            return fetch_node_from_tail(index);
        }
        else
        {
            return fetch_node_from_head(index);
        }
    }

    void remove_node_at_index(const int index)
    {
        Node *to_be_removed = fetch_node_at_index(index);
        if (index == _size -1)
        {
            to_be_removed->previous->next = nullptr;
            tail = to_be_removed->previous;
        }
        else if (index == 0)
        {
            head = to_be_removed->next;
            to_be_removed->next->previous = nullptr;
        }
        
        else
        {
            to_be_removed->next->previous = to_be_removed->previous;
            to_be_removed->previous->next = to_be_removed->next;
        }
        _size--;
        delete to_be_removed;
    }

  public:
    LinkedList()
    {}

    LinkedList(const std::vector<int>& data)
    {
        _size = 0;

        std::vector<int>::const_iterator it;
        for (it = data.begin(); it != data.end(); it++)
        {
            append(*it);
        }
    }

    ~LinkedList()
    {
        Node *current = head;
        Node *next = nullptr;
        // Move node until we are at the last element
        while (current != nullptr)
        {
            next = current->next;
            delete current;
            current = next;
        }
    }
    

    /**
     * @brief Print values in the list
     *
     */
    void print() const
    {
        std::cout << "[";
        if (head != nullptr)
        {
            Node *current = head;
            while (current->next != nullptr)
            {
                std::cout << current->value;
                std::cout << ", ";
                current = current->next;
            }
            std::cout << current->value;
        }
        std::cout << "]\n";
    }

    /**
     * @brief Print values in the list in the reverse order
     *
     */
    void print_reversed() const
    {
        std::cout << "[";
        if (tail != nullptr)
        {
            Node *current = tail;
            while (current->previous != nullptr)
            {
                std::cout << current->value;
                std::cout << ", ";
                current = current->previous;
            }
            std::cout << current->value;
        }
        std::cout << "]\n";
    }

    /**
     * @brief Return the length of the list
     *
     * @return int The length
     */
    int length() const
    {
        return _size;
    }

    /**
     * @brief Return min value in list
     * 
     * @return int 
     */
    int min() const
    {
        Node *current = head;
        int potential_min = current->value;
        while (current->next != nullptr)
        {
            current = current->next;
            if (current->value < potential_min)
            {
                potential_min = current->value;
            }
        }
        return potential_min;
    }

    /**
     * @brief Return max value in list
     * 
     * @return int 
     */
    int max() const
    {
        Node *current = head;
        int potential_max = current->value;
        while (current->next != nullptr)
        {
            current = current->next;
            if (current->value > potential_max)
            {
                potential_max = current->value;
            }
        }
        return potential_max;
    }

    /**
     * @brief Add element to the beginning of the list
     *
     * @param val The value to be added
     */
    void push_front(const int val)
    {
        if (head == nullptr && tail == nullptr)
        {
            head = new Node{val, nullptr, nullptr};
            tail = head;
        }
        else
        {
            head = new Node{val, head, nullptr};
            head->next->previous = head;
        }
        _size++;
    }

    /**
     * @brief Add element to the end of the list
     * 
     * @param val 
     */
    void append(const int val)
    {
        if (head == nullptr && tail == nullptr)
        {
            tail = new Node{val, nullptr, nullptr};
            head = tail;
        }
        else
        {
            tail = new Node{val, nullptr, tail};
            tail->previous->next = tail;
        }
        _size++;
    }

    /**
     * @brief Insert element at index
     * 
     * @param val 
     * @param index 
     */
    void insert(const int val, const int index)
    {
        if (index == 0)
        {
            push_front(val);
        }
        else if (index == _size)
        {
            append(val);
        }
        else
        {
            check_index_out_of_bounds(index);
            Node *node_location;
            Node *to_be_inserted;
            node_location = fetch_node_at_index(index);
            to_be_inserted = new Node{val, node_location, node_location->previous};
            node_location->previous = to_be_inserted;
            to_be_inserted->previous->next = to_be_inserted;
            to_be_inserted->next->previous = to_be_inserted;
            _size++;
        }

    }

    /**
     * @brief Remove value at index
     * 
     * @param index 
     */
    void remove(const int index)
    {
        check_index_out_of_bounds(index);
        remove_node_at_index(index);
    }

    /**
     * @brief Pop value at index
     * 
     * @param index 
     * @return int 
     */
    int pop(const int index)
    {
        int val = fetch_node_at_index(index)->value;
        remove(index);
        return val;
    }

    /**
     * @brief Standard pop function
     * 
     * @return int 
     */
    int pop()
    {
        return pop(_size - 1);
    }

    /**
     * @brief Overload of [] operator
     * 
     * @param index 
     * @return int& 
     */
    int& operator[](const int index) const
    {
        check_index_out_of_bounds(index);
        return fetch_node_at_index(index)->value;
    }

};
