import csv
import sys
import time
from data_generator import generate_positive_array, get_dataset_sizes
from algorithms import (
    selection_sort,
    bubble_sort_original,
    bubble_sort_optimised,
    insertion_sort_iterative,
    insertion_sort_recursive,
    insertion_sort_binary,
    merge_sort,
    quick_sort_first,
    quick_sort_middle,
    quick_sort_last,
)

# Increase recursion limit for recursive algorithms
sys.setrecursionlimit(1_050_000)


def get_algorithms():
    return [
        ("Selection Sort", selection_sort),
        ("Original Bubble Sort", bubble_sort_original),
        ("Optimised Bubble Sort", bubble_sort_optimised),
        ("Iterative Insertion Sort", insertion_sort_iterative),
        ("Recursive Insertion Sort", insertion_sort_recursive),
        ("Iterative Binary Insertion Sort", insertion_sort_binary),
        ("Merge Sort", merge_sort),
        ("Quick Sort (p = first)", quick_sort_first),
        ("Quick Sort (p = middle)", quick_sort_middle),
        ("Quick Sort (p = last)", quick_sort_last),
    ]


def run_benchmarks(output_csv: str = "results.csv") -> None:
    sizes = get_dataset_sizes()
    algorithms = get_algorithms()

    with open(output_csv, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Array_Size_Label", "Array_Size_N", "Algorithm", "Time_Seconds", "Status"])

        for label, n in sizes.items():
            print(f"\n==================== Array Size: {label} (n = {n}) ====================")
            base_array = generate_positive_array(n, seed=42)

            for algo_name, algo_func in algorithms:
                # Note: Recursive Insertion Sort at n = 10^6 can hit Python C-stack limits
                if algo_name == "Recursive Insertion Sort" and n >= 10**6:
                    msg = "Skipped (Recursion stack overflow at n=10^6)"
                    print(f"{algo_name:<32} | {msg}")
                    writer.writerow([label, n, algo_name, "N/A", msg])
                    file.flush()
                    continue

                data_copy = base_array.copy()
                start_time = time.perf_counter()
                sorted_arr = algo_func(data_copy)
                elapsed = time.perf_counter() - start_time

                # Verify correctness
                assert sorted_arr == sorted(base_array), f"Sorting failed for {algo_name}!"

                print(f"{algo_name:<32} | {elapsed:.6f} seconds")
                writer.writerow([label, n, algo_name, f"{elapsed:.6f}", "Completed"])
                file.flush()


if __name__ == "__main__":
    run_benchmarks()
    print("\nAll completed results saved to results.csv")