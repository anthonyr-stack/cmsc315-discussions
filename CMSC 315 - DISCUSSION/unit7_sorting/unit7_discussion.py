
"""
====================================================
UNIT 7 DISCUSSION: Sorting Algorithms
====================================================
Author: Anthony Romero
Algorithms: Bubble Sort and Merge Sort
Scenario: Streaming Platform Recommendations
====================================================
"""

import time
import random


def bubble_sort(data):
    # Create a copy to preserve the original dataset.
    arr = data.copy()
    n = len(arr)

    # Compare adjacent elements and swap when necessary.
    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Stop early if the list is already sorted.
        if not swapped:
            break

    return arr


def merge_sort(data):
    # Base case: empty or single-element lists.
    if len(data) <= 1:
        return data.copy()

    # Divide the dataset into two smaller lists.
    middle = len(data) // 2

    left = merge_sort(data[:middle])
    right = merge_sort(data[middle:])

    # Combine the sorted halves.
    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    # Compare elements from both sorted lists.
    while i < len(left) and j < len(right):

        # Choosing the left element when values are equal
        # preserves the stability of Merge Sort.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any remaining elements.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def compare_algorithms(data, name):
    print("\nDataset:", name)
    print("Original:", data)

    # Measure Bubble Sort execution time.
    start = time.perf_counter()
    bubble_result = bubble_sort(data)
    bubble_time = time.perf_counter() - start

    # Measure Merge Sort execution time.
    start = time.perf_counter()
    merge_result = merge_sort(data)
    merge_time = time.perf_counter() - start

    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)

    print(f"Bubble Sort time: {bubble_time:.8f} seconds")
    print(f"Merge Sort time: {merge_time:.8f} seconds")

    # Verify that both algorithms sort correctly.
    assert bubble_result == sorted(data)
    assert merge_result == sorted(data)

    print("Test result: PASSED")


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # Test multiple datasets and edge cases.
    datasets = {
        "Random Data": [45, 12, 89, 33, 17],
        "Already Sorted": [10, 20, 30, 40, 50],
        "Reverse Sorted": [50, 40, 30, 20, 10],
        "Duplicate Values": [30, 10, 30, 20, 10],
        "Empty List": [],
        "Single Element": [25],
        "Negative Numbers": [-5, 10, -20, 0, 15]
    }

    for name, data in datasets.items():
        compare_algorithms(data, name)

    # Compare performance using a larger dataset.
    print("\n=== LARGE DATASET PERFORMANCE ===")

    random.seed(42)
    large_data = [
        random.randint(1, 10000)
        for _ in range(5000)
    ]

    start = time.perf_counter()
    bubble_result = bubble_sort(large_data)
    bubble_time = time.perf_counter() - start

    start = time.perf_counter()
    merge_result = merge_sort(large_data)
    merge_time = time.perf_counter() - start

    assert bubble_result == sorted(large_data)
    assert merge_result == sorted(large_data)

    print("Dataset size:", len(large_data))
    print(f"Bubble Sort: {bubble_time:.8f} seconds")
    print(f"Merge Sort: {merge_time:.8f} seconds")
    print("Large dataset test: PASSED")

    # Real-world streaming platform example.
    print("\n=== STREAMING PLATFORM EXAMPLE ===")

    movie_ratings = [85, 92, 76, 98, 88, 92]

    print("Original ratings:", movie_ratings)
    print("Bubble Sort:", bubble_sort(movie_ratings))
    print("Merge Sort:", merge_sort(movie_ratings))

    print("\nAll sorting tests completed successfully.")


if __name__ == "__main__":
    main()
