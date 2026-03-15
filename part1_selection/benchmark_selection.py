"""
benchmark_selection.py

Empirically compares deterministic selection and randomized selection
on different input sizes and distributions.

Run:
    python benchmark_selection.py
"""

import random
import time
from statistics import mean

from deterministic_select import deterministic_select
from randomized_select import randomized_select


def generate_random_array(n: int):
    return [random.randint(0, n * 10) for _ in range(n)]


def generate_sorted_array(n: int):
    return list(range(n))


def generate_reverse_sorted_array(n: int):
    return list(range(n, 0, -1))


def benchmark_algorithm(algorithm, arr, k, trials=5):
    times = []
    for _ in range(trials):
        copy_arr = arr[:]
        start = time.perf_counter()
        algorithm(copy_arr, k)
        end = time.perf_counter()
        times.append(end - start)
    return mean(times)


def run_benchmarks():
    input_sizes = [100, 500, 1000, 3000, 5000]
    distributions = {
        "Random": generate_random_array,
        "Sorted": generate_sorted_array,
        "Reverse Sorted": generate_reverse_sorted_array,
    }

    print("=" * 80)
    print("Benchmarking Deterministic Select vs Randomized Select")
    print("=" * 80)

    for dist_name, generator in distributions.items():
        print(f"\nDistribution: {dist_name}")
        print("-" * 80)
        print(f"{'n':<10}{'Deterministic (s)':<25}{'Randomized (s)':<25}")
        print("-" * 80)

        for n in input_sizes:
            arr = generator(n)
            k = n // 2

            det_time = benchmark_algorithm(deterministic_select, arr, k)
            rand_time = benchmark_algorithm(randomized_select, arr, k)

            print(f"{n:<10}{det_time:<25.8f}{rand_time:<25.8f}")


if __name__ == "__main__":
    run_benchmarks()