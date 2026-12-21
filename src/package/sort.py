from .errors import InvalidTypeError


def bubble_sort(arr):
    if not isinstance(arr, list):
        raise InvalidTypeError("сортировка работает для массива")
    for i in range(len(arr) - 1):
        swap = False
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j+1]:
                swap = True
                arr[j], arr[j+1] = arr[j+1], arr[j]
        if not swap:
            break
    return arr

def merge_sort_valid(arr):
    if len(arr) == 0:
        return []
    if len(arr) == 1:
        arr_c = arr.copy()
        return arr_c
    mid = len(arr) // 2
    left = merge_sort_valid(arr[:mid])
    right = merge_sort_valid(arr[mid:])
    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if not isinstance(arr, list):
        raise InvalidTypeError("сортировка работает для массива")
    return merge_sort_valid(arr)