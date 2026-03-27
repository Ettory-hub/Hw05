import time
import random
from sorting import mergesort, quicksort, quicksort_novel


def run_merge(arr):
    mergesort(arr)


def run_quick(arr):
    quicksort(arr, 0, len(arr) - 1)


def run_quick_variant(arr):
    quicksort_novel(arr, 0, len(arr) - 1)


def average_time(sort_func, arr, trials=5):
    total = 0

    for _ in range(trials):
        copy_arr = arr[:]
        start = time.perf_counter()
        sort_func(copy_arr)
        end = time.perf_counter()
        total += (end - start)

    return total / trials


def main():
    sizes = [100, 500, 1000, 2000, 5000]
    trials = 5

    print("Sorting Benchmark Results")
    print("-" * 70)
    print(f"{'Size':<10}{'Mergesort':<20}{'Quicksort':<20}{'Variant':<20}")

    for size in sizes:
        arr = [random.randint(-10000, 10000) for _ in range(size)]

        merge_time = average_time(run_merge, arr, trials)
        quick_time = average_time(run_quick, arr, trials)
        variant_time = average_time(run_quick_variant, arr, trials)

        print(f"{size:<10}{merge_time:<20.6f}{quick_time:<20.6f}{variant_time:<20.6f}")


if __name__ == "__main__":
    main()