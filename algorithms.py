import bisect


def selection_sort(arr: list[int]) -> list[int]:
    """Sort a list in-place using Selection Sort and return it."""
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def bubble_sort_original(arr: list[int]) -> list[int]:
    """Sort a list in-place using standard (unoptimised) Bubble Sort."""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def bubble_sort_optimised(arr: list[int]) -> list[int]:
    """Sort a list in-place using Optimised Bubble Sort with early exit."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def insertion_sort_iterative(arr: list[int]) -> list[int]:
    """Sort a list in-place using Iterative Insertion Sort."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def insertion_sort_recursive(arr: list[int], n: int | None = None) -> list[int]:
    """Sort a list in-place using Recursive Insertion Sort."""
    if n is None:
        n = len(arr)
    if n <= 1:
        return arr

    insertion_sort_recursive(arr, n - 1)

    last = arr[n - 1]
    j = n - 2
    while j >= 0 and arr[j] > last:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = last
    return arr


def insertion_sort_binary(arr: list[int]) -> list[int]:
    """Sort a list in-place using Iterative Binary Insertion Sort."""
    for i in range(1, len(arr)):
        key = arr[i]
        pos = bisect.bisect_right(arr, key, 0, i)
        for j in range(i, pos, -1):
            arr[j] = arr[j - 1]
        arr[pos] = key
    return arr


def merge_sort(arr: list[int]) -> list[int]:
    """Sort a list using Merge Sort and return the sorted list."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort_first(arr: list[int]) -> list[int]:
    """Sort a list using Quick Sort with pivot = first element."""
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort_first(left) + middle + quick_sort_first(right)


def quick_sort_middle(arr: list[int]) -> list[int]:
    """Sort a list using Quick Sort with pivot = middle element."""
    if len(arr) <= 1:
        return arr
    mid_idx = len(arr) // 2
    pivot = arr[mid_idx]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort_middle(left) + middle + quick_sort_middle(right)


def quick_sort_last(arr: list[int]) -> list[int]:
    """Sort a list using Quick Sort with pivot = last element."""
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quick_sort_last(left) + middle + quick_sort_last(right)


if __name__ == "__main__":
    test_data = [64, 25, 12, 22, 11]
    print("Selection Sort:              ", selection_sort(test_data.copy()))
    print("Original Bubble Sort:        ", bubble_sort_original(test_data.copy()))
    print("Optimised Bubble Sort:       ", bubble_sort_optimised(test_data.copy()))
    print("Iterative Insertion Sort:    ", insertion_sort_iterative(test_data.copy()))
    print("Recursive Insertion Sort:    ", insertion_sort_recursive(test_data.copy()))
    print("Iterative Binary Insertion:  ", insertion_sort_binary(test_data.copy()))
    print("Merge Sort:                  ", merge_sort(test_data.copy()))
    print("Quick Sort (p = first):      ", quick_sort_first(test_data.copy()))
    print("Quick Sort (p = middle):     ", quick_sort_middle(test_data.copy()))
    print("Quick Sort (p = last):       ", quick_sort_last(test_data.copy()))