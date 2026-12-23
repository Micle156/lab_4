from .generators import (
    gen_duplicate,
    gen_inv,
    gen_random,
    gen_sort,
    gen_sort_2,
)
from .sort import bubble_sort, merge_sort

GENERATORS = {
    "random": gen_random,
    "sorted": gen_sort,
    "reversed": gen_inv,
    "nearly_sorted": gen_sort_2,
    "duplicates": gen_duplicate,
}

ALGORITHMS = {
    "bubble": bubble_sort,
    "merge": merge_sort,
}

ALGO_SIZE = {
    "bubble": [100, 1000, 10000],
    "merge": [100, 1000, 10000],
}

SEED = 40