#ifndef LINKED_ARRAY_LIST_H
#define LINKED_ARRAY_LIST_H

#include"array_list.cpp"
#include<memory>

struct ArrayListNode
{
    std::unique_ptr<ArrayList> value_;
    ArrayListNode *next_;
    ArrayListNode *previous_;
    ArrayListNode(std::vector<int> values, ArrayListNode *prev, ArrayListNode *next);
};

class LinkedArrayList
{
private:
    ArrayListNode *head_ = nullptr;
    ArrayListNode *tail_ = nullptr;
    int size_ = 0;

public:
    LinkedArrayList();
    ~LinkedArrayList();
    std::unique_ptr<ArrayList> &operator[](int index);
    void print();
    void append(std::vector<int>);
};

#endif