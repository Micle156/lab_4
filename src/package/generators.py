import random

from .errors import InvalidTypeError, InvalidValueError


def validation(len_arr):
    if isinstance(len_arr, bool) or not isinstance(len_arr, int):
        raise InvalidTypeError("длина массива должна быть целым числом")
    if len_arr < 0:
        raise InvalidValueError("длина массива должна быть неотрицательна")

def gen_random(len_arr, seed):
    validation(len_arr)
    gen = random.Random(seed)
    return [gen.randint(-10**6, 10**6) for i in range(len_arr)]

def gen_sort(len_arr, seed):
    validation(len_arr)
    gen = random.Random(seed)
    return sorted([gen.randint(-10**6, 10**6) for i in range(len_arr)])

def gen_inv(len_arr, seed):
    validation(len_arr)
    gen = random.Random(seed)
    return sorted([gen.randint(-10**6, 10**6) for i in range(len_arr)])[::-1]

def gen_sort_2(len_arr, seed):
    validation(len_arr)
    if len_arr == 0:
        return []
    gen = random.Random(seed)
    arr = sorted([gen.randint(-10**6, 10**6) for i in range(len_arr)])
    if len_arr == 1:
        return arr
    swap = max(1, len_arr // 100)
    for ind in range(swap):
        i = gen.randrange(len_arr)
        j = gen.randrange(len_arr - 1)
        if j == i:
            j+=1
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def gen_duplicate(len_arr, seed):
    validation(len_arr)
    gen = random.Random(seed)
    return [
        gen.randint(1, max(1, len_arr // 10)) 
        for i in range(len_arr)
        ]