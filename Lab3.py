print("Lab 3 - Software Unit Testing with PyTest")

SORT_ASCENDING = 0
SORT_DESCENDING = 1

def bubble_sort(arr, sorting_order):
    # Check if any values are not integers (REQ-05)
    for val in arr:
        if not isinstance(val, int):
            return 2

    # Copy input list to results list
    arr_result = arr.copy()
    # Get number of elements in the list
    n = len(arr_result)

    # If 0 numbers entered, return 0 (REQ-04)
    if n == 0:
        return 0

    if n < 10:
        # Traverse through all array elements
        for i in range(n - 1):
            for j in range(0, n - i - 1):
                if sorting_order == SORT_ASCENDING:
                    if arr_result[j] > arr_result[j + 1]:
                        arr_result[j], arr_result[j + 1] = arr_result[j + 1], arr_result[j]
                elif sorting_order == SORT_DESCENDING:
                    if arr_result[j] < arr_result[j + 1]:
                        arr_result[j], arr_result[j + 1] = arr_result[j + 1], arr_result[j]
                else:
                    arr_result = []
    else:
        # If >= 10 numbers, return 1 (REQ-03)
        return 1

    return arr_result

def main():
    arr = [64, 34, 25, 12, 22, 11, 90]
    result = bubble_sort(arr, SORT_ASCENDING)
    print("\nSorted array in ascending order: ")
    print(result)
    print("Sorted array in descending order: ")
    result = bubble_sort(arr, SORT_DESCENDING)
    print(result)

if __name__ == "__main__":
    main()