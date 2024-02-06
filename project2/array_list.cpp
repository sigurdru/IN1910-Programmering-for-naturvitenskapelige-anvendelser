#include <iostream>
#include <stdexcept>
#include <vector>

class ArrayList
{
  private:
    // Array containing the acutaul data in the list
    int *_data;
    // Capacity of the array
    int _capacity = 1;
    // Size of the array
    int _size = 0;
    int _growth_factor = 2;

    /**
     * @brief duh!
     * 
     * @param array_to_be_filled 
     */
    void make_temp_copy(int *array_to_be_filled) const
    {
        for (int i = 0; i < _size; i++)
        {
            array_to_be_filled[i] = _data[i];
        }
    }

    /**
     * @brief Make array bigger
     *
     */
    void resize()
    {
        _capacity *= _growth_factor;
        int *new_data = new int[_capacity];
        make_temp_copy(new_data);
        delete[] _data;
        _data = new_data;
    }

    /**
     * @brief duh!
     * 
     * @param index 
     */
    void shift_values_one_back(const int index)
    {
        for (int i = index; i < _size - 1; i++)
        {
            _data[i] = _data[i + 1];
        }
    }

    /**
     * @brief duh!
     * 
     */
    void reduce_size_by_one()
    {
        _size--;
    }

    /**
     * @brief reduce capacity
     * 
     */
    void shrink_to_fit()
    {
        int new_size = 2;
        while (new_size < _size)

        {
            new_size *= 2;
        }
        int *new_data = new int[new_size];
        _capacity=new_size;
        make_temp_copy(new_data);
        delete[] _data;
        _data = new_data;
    }

    /**
     * @brief check if less than 25 percent of capacity is used
     * 
     * @return true 
     * @return false 
     */
    bool less_than_25_percent_used() const
    {
        if (_size/_capacity < 0.25)
        {
            return true;
        }
        else
        {
            return false;
        }
    } 

    /**
     * @brief find out if resize should be done, then do it
     * 
     */
    void find_out_if_I_sould_resize_and_do_it_if_that_is_the_case()
    {
        if (less_than_25_percent_used())
        {
            shrink_to_fit();
        }
    }

public:
    // Default constructor
    ArrayList()
    {
        _data = new int[_capacity];
    }

    /**
     * @brief Construct a new Array List object
     * 
     * @param data 
     */
    ArrayList(const std::vector<int> &data)
    {
        _size = data.size();
        _capacity = _size;
        _data = new int[_capacity];
        for (int i = 0; i < _size; i++)
        {
            _data[i] = data[i];
        }
    }

    // Destructor
    ~ArrayList()
    {
        delete[] _data;
    }

    /**
     * @brief find index of smallest value
     * 
     * @return int 
     */
    int argmin() const
    {
        int potential_min = _data[0];
        int potential_idx = 0;
        for (int i = 1; i < _size; i++)
        {
            if (potential_min > _data[i])
            {
                potential_min = _data[i];
                potential_idx = i;
            }
        }
        return potential_idx;

    }

    /**
     * @brief find index of biggest value
     * 
     * @return int 
     */
    int argmax() const
    {
        int potential_max = _data[0];
        int potential_idx = 0;
        for (int i = 1; i < _size; i++)
        {
            if (potential_max < _data[i])
            {
                potential_max = _data[i];
                potential_idx = i;
            }
        }
        return potential_idx;
    }

    /**
     * @brief return smallest value
     * 
     * @return int 
     */
    int min() const
    {
        return _data[argmin()];
    }

    /**
     * @brief return biggest value
     * 
     * @return int 
     */
    int max() const
    {
        return _data[argmax()];
    }

    /**
     * @brief return number of times value is in array
     * 
     * @param value 
     * @return int 
     */
    int count(int value) const
    {
        int counter = 0;
        for (int i = 0; i < _size; i++)
        {
            if (_data[i] == value)
            {
                counter++;
            }
        }
        return counter;
    }

    /**
     * @brief duh!
     * 
     * @return int 
     */
    int capacity() const
    {
        return _capacity;
    }

    /**
     * @brief remove and return val at index
     * 
     * @param index 
     * @return int 
     */
    int pop(const int index)
    {
        int temp_val = _data[index];
        shift_values_one_back(index);
        reduce_size_by_one();
        find_out_if_I_sould_resize_and_do_it_if_that_is_the_case();
        return temp_val;
    }

    /**
     * @brief remove and return last element
     * 
     * @return int 
     */
    int pop()
    {
        reduce_size_by_one();
        int temp_val = _data[_size];
        find_out_if_I_sould_resize_and_do_it_if_that_is_the_case();
        return temp_val;
    }

    /**
     * @brief remove val at index
     * 
     * @param index 
     */
    void remove(const int index)
    {
        shift_values_one_back(index);
        reduce_size_by_one();
        find_out_if_I_sould_resize_and_do_it_if_that_is_the_case();
    }

    /**
     * @brief insert val at index
     * 
     * @param val 
     * @param index 
     */
    void insert(int val, const int index)
    {
        if ((index < 0) || (index >= _size + 1))
        {
            throw std::range_error("Index is out of bounds");
        }
        if (_size >= _capacity)
        {
            resize();
        }
        _size++;
        int temp_val;
        for(int i = index; i<_size; i++)
        {
            temp_val = _data[i];
            _data[i] = val;
            val = temp_val;
        }
    }

    /**
     * @brief Add integer to the end of the list
     * 
     * @param data 
     */
    void append(int data)
    {
        if (_size >= _capacity)
        {
            resize();
        }
        _data[_size] = data;
        _size++;
    }

    // Length of array
    int length() const
    {
        return _size;
    }

    /**
     * @brief Get value at a given index.
     * Throws a range error in index if out of bounds
     *
     * @param index The index
     * @return int The value at that index
     */
    int get(int index) const
    {
        if ((index < 0) || (index >= _size))
        {
            throw std::range_error("Index is out of bounds");
        }
        return _data[index];
    }

    /**
     * @brief Prints the array
     *
     */
    void print() const
    {
        std::cout << "ArrayList([";
        for (int i = 0; i < _size - 1; i++)
        {
            std::cout << _data[i] << ", ";
        }
        std::cout << _data[_size - 1] << "])\n";
    }

    /**
     * @brief Get a reference to the value at a given index.
     * Throws a range error in index if out of bounds
     *
     * @param index The index
     * @return int The value at that index
     */
    int &operator[](const int index) const
    {
        if ((index < 0) || (index >= _size))
        {
            throw std::range_error("Index is out of bounds");
        }
        return _data[index];
    }
};