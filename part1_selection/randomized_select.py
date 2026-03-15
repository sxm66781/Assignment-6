"""
randomized_select.py

Implements Randomized Quickselect for finding the k-th smallest element
in expected O(n) time.

Run:
    python randomized_select.py
"""

import random
from typing import List


def partition_three_way(arr: List[int], pivot: int):
    """
    Partition the array into three lists:
    less than pivot, equal to pivot, greater than pivot.
    """
    lows = []
    highs = []
    pivots = []

    for value in arr:
        if value < pivot:
            lows.append(value)
        elif value > pivot:
            highs.append(value)
        else:
            pivots.append(value)

    return lows, pivots, highs


def randomized_select(arr: List[int], k: int) -> int:
    """
    Returns the k-th smallest element using randomized quickselect.

    Parameters:
        arr: List[int] - input array
        k: int - zero-based index

    Returns:
        int - the k-th smallest element
    """
    if not arr:
        raise ValueError("Array must not be empty.")
    if k < 0 or k >= len(arr):
        raise IndexError("k is out of bounds.")

    if len(arr) == 1:
        return arr[0]

    pivot = random.choice(arr)
    lows, pivots, highs = partition_three_way(arr, pivot)

    if k < len(lows):
        return randomized_select(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return randomized_select(highs, k - len(lows) - len(pivots))


def kth_smallest(arr: List[int], k: int) -> int:
    """
    User-friendly wrapper using 1-based k.
    """
    return randomized_select(arr, k - 1)


if __name__ == "__main__":
    sample = [12, 3, 5, 7, 4, 19, 26, 3, 7, 8]
    k = 4
    print(f"Array: {sample}")
    print(f"{k}-th smallest element:", kth_smallest(sample, k))