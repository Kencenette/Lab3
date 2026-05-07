import Lab3
print("Test_Lab3")

def test_bubble_sort_ascending():
    result = []
    input_arr = [64, 34, 25, 12, 22, 11, 90]
    test_arr = [11, 12, 22, 25, 34, 64, 90]
    result = Lab3.bubble_sort(input_arr, Lab3.SORT_ASCENDING)
    assert (result == test_arr)

def test_bubble_sort_descending():
    result = []
    input_arr = [64, 34, 25, 12, 22, 11, 90]
    test_arr = [90, 64, 34, 25, 22, 12, 11]
    result = Lab3.bubble_sort(input_arr, Lab3.SORT_DESCENDING)
    assert (result == test_arr)

def test_bubble_sort_invalid():
    result = []
    input_arr = [64, 34, 25, 12, 22, 11, 90]
    result = Lab3.bubble_sort(input_arr, 3)
    assert (result == [])

# REQ-03: >= 10 numbers → return 1
def test_bubble_sort_ten_or_more_numbers():
    result = Lab3.bubble_sort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], Lab3.SORT_ASCENDING)
    assert (result == 1)

# REQ-04: 0 numbers → return 0
def test_bubble_sort_zero_numbers():
    result = Lab3.bubble_sort([], Lab3.SORT_ASCENDING)
    assert (result == 0)

# REQ-05: non-integers → return 2
def test_bubble_sort_non_integers():
    result = Lab3.bubble_sort([1, 2, "hello"], Lab3.SORT_ASCENDING)
    assert (result == 2)