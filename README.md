# Linear Search vs Binary Search

A Python project that compares the performance of two fundamental searching algorithms: Linear Search and Binary Search.

## Project Objective

The purpose of this project is to explore how different searching algorithms perform with increasing input sizes and different search scenarios.

## Algorithms

### Linear Search
- Checks elements one by one until the target is found.
- Works with sorted and unsorted data.
- Time Complexity: O(n)
- Space Complexity: O(1)

### Binary Search
- Divides the search range in half at each step.
- Requires the input data to be sorted.
- Time Complexity: O(log n)
- Space Complexity: O(1)

## Benchmark Configuration

The algorithms are compared using the following input sizes:

- 1,000 elements
- 10,000 elements
- 100,000 elements
- 1,000,000 elements

Search scenarios:
- First element
- Middle element
- Last element
- Target not found

The `timeit` module is used to measure execution time. The median of repeated measurements is used for comparison.

## Testing

Basic test cases are included to check:
- Empty lists
- Single-element lists
- Successful searches
- Unsuccessful searches

## Technologies

- Python
- timeit
- statistics
- typing

## How to Run

Make sure Python is installed, then run:

```bash
python search_comparison.py
```

## Notes

- Binary Search requires sorted input.
- Actual benchmark results depend on the computer and Python environment.
- Measurements include function-call overhead.

## Project Purpose

An educational project for practicing Python, algorithms, time complexity, testing, and performance benchmarking.
