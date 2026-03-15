"""
deterministic_select.py

Implements the deterministic selection algorithm (Median of Medians)
for finding the k-th smallest element in worst-case O(n) time.

Run:
    python deterministic_select.py
"""

from typing import List


def insertion_sort(arr: List[int]) -> List[int]:
    """Sort a small list using insertion sort and return the sorted list."""
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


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


def median_of_medians(arr: List[int]) -> int:
    """
    Returns a good pivot using the Median of Medians strategy.
    """
    n = len(arr)
    if n <= 5:
        return insertion_sort(arr)[n // 2]

    groups = [arr[i:i + 5] for i in range(0, n, 5)]
    medians = [insertion_sort(group)[len(group) // 2] for group in groups]

    return deterministic_select(medians, len(medians) // 2)


def deterministic_select(arr: List[int], k: int) -> int:
    """
    Returns the k-th smallest element in arr using worst-case linear-time selection.

    Parameters:
        arr: List[int] - input array
        k: int - zero-based index (0 means smallest element)

    Returns:
        int - the k-th smallest element
    """
    if not arr:
        raise ValueError("Array must not be empty.")
    if k < 0 or k >= len(arr):
        raise IndexError("k is out of bounds.")

    if len(arr) == 1:
        return arr[0]

    pivot = median_of_medians(arr)
    lows, pivots, highs = partition_three_way(arr, pivot)

    if k < len(lows):
        return deterministic_select(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return deterministic_select(highs, k - len(lows) - len(pivots))


def kth_smallest(arr: List[int], k: int) -> int:
    """
    User-friendly wrapper using 1-based k.
    Example: k=1 returns the smallest element.
    """
    return deterministic_select(arr, k - 1)


if __name__ == "__main__":
    sample = [12, 3, 5, 7, 4, 19, 26, 3, 7, 8]
    k = 4
    print(f"Array: {sample}")
    print(f"{k}-th smallest element:", kth_smallest(sample, k))