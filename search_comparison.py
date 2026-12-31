
import statistics
import timeit
from typing import Sequence


def linear_search(arr: Sequence[int], target: int) -> int:
    """Return the index of target using linear search, or -1 if absent."""
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1


def binary_search(arr: Sequence[int], target: int) -> int:
    """Return the index of target using binary search, or -1 if absent.

    The input sequence must be sorted in ascending order.
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def test_search_algorithms():
    """Check both algorithms against common edge cases."""
    test_cases = [
        ([], 5, -1),
        ([10], 10, 0),
        ([10], 5, -1),
        ([1, 2, 3, 4, 5], 1, 0),
        ([1, 2, 3, 4, 5], 3, 2),
        ([1, 2, 3, 4, 5], 5, 4),
        ([1, 2, 3, 4, 5], 8, -1),
    ]

    for arr, target, expected in test_cases:
        assert linear_search(arr, target) == expected
        assert binary_search(arr, target) == expected

    print("All tests passed!")


INPUT_SIZES = [1_000, 10_000, 100_000, 1_000_000]
REPEAT = 7


def get_number(size: int) -> int:
    """Choose benchmark iterations based on input size."""
    if size <= 1_000:
        return 100
    elif size <= 10_000:
        return 20
    elif size <= 100_000:
        return 5
    return 1


def measure_time(func, arr, target, number):
    """Measure execution time and return median microseconds per call."""
    timings = timeit.repeat(
        lambda: func(arr, target),
        repeat=REPEAT,
        number=number,
    )

    median_seconds = statistics.median(timings) / number
    return median_seconds * 1_000_000


def run_benchmark():
    """Compare search performance across input sizes and scenarios."""
    scenarios = ["First", "Middle", "Last", "Not Found"]

    print("\nSEARCH ALGORITHMS BENCHMARK")
    print("=" * 75)

    for size in INPUT_SIZES:
        arr = list(range(size))
        number = get_number(size)

        targets = [
            arr[0],
            arr[size // 2],
            arr[-1],
            -1,
        ]

        print(f"\nInput size: {size:,}")
        print("-" * 75)
        print(
            f"{'Scenario':<12}"
            f"{'Linear (µs)':>18}"
            f"{'Binary (µs)':>18}"
            f"{'Speedup':>15}"
        )

        for scenario, target in zip(scenarios, targets):
            linear_time = measure_time(
                linear_search, arr, target, number
            )
            binary_time = measure_time(
                binary_search, arr, target, number
            )

            speedup = linear_time / binary_time

            print(
                f"{scenario:<12}"
                f"{linear_time:>18.3f}"
                f"{binary_time:>18.3f}"
                f"{speedup:>14.2f}x"
            )


def display_complexity():
    """Display theoretical time and space complexity."""
    print("\nTHEORETICAL COMPLEXITY")
    print("=" * 50)
    print(f"{'Algorithm':<18}{'Time':<15}{'Space':<10}")
    print("-" * 50)
    print(f"{'Linear Search':<18}{'O(n)':<15}{'O(1)':<10}")
    print(f"{'Binary Search':<18}{'O(log n)':<15}{'O(1)':<10}")


def main():
    test_search_algorithms()
    run_benchmark()
    display_complexity()


if __name__ == "__main__":
    main()
