def bubble_sort(arr):
    n = len(arr)
    arr_copy = arr.copy()

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
        if not swapped:
            break

    return arr_copy

def bubble_sort_with_steps(arr):
    n = len(arr)
    arr_copy = arr.copy()
    steps = []

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
                steps.append(arr_copy.copy())
        if not swapped:
            break

    return arr_copy, steps

if __name__ == "__main__":
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test_array}")
    sorted_array = bubble_sort(test_array)
    print(f"Sorted array: {sorted_array}")

    small_array = [5, 2, 8, 1]
    sorted_result, steps = bubble_sort_with_steps(small_array)
    print(f"\nSorting {small_array} step by step:")
    for i, step in enumerate(steps, 1):
        print(f"Step {i}: {step}")