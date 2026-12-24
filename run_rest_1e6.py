import csv
import sys
import time
from data_generator import generate_positive_array
from algorithms import (
    insertion_sort_iterative,
    insertion_sort_recursive,
    insertion_sort_binary,
    merge_sort,
    quick_sort_first,
    quick_sort_middle,
    quick_sort_last,
)

sys.setrecursionlimit(1_050_000)


def main() -> None:
    n = 10**6
    label = "10^6"
    print(f"Generating array of size {label} (n = {n})...")
    base_array = generate_positive_array(n, seed=42)

    remaining_algos = [
        ("Iterative Insertion Sort", insertion_sort_iterative),
        ("Recursive Insertion Sort", insertion_sort_recursive),
        ("Iterative Binary Insertion Sort", insertion_sort_binary),
        ("Merge Sort", merge_sort),
        ("Quick Sort (p = first)", quick_sort_first),
        ("Quick Sort (p = middle)", quick_sort_middle),
        ("Quick Sort (p = last)", quick_sort_last),
    ]

    with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for algo_name, algo_func in remaining_algos:
            if algo_name == "Recursive Insertion Sort":
                msg = "Skipped (Recursion stack overflow at n=10^6)"
                print(f"{algo_name:<32} | {msg}")
                writer.writerow([label, n, algo_name, "N/A", msg])
                file.flush()
                continue

            print(f"Running {algo_name} on n={n}...")
            data_copy = base_array.copy()
            start_time = time.perf_counter()
            sorted_arr = algo_func(data_copy)
            elapsed = time.perf_counter() - start_time

            assert sorted_arr == sorted(base_array), f"Sorting failed for {algo_name}!"
            print(f"{algo_name:<32} | {elapsed:.6f} seconds")
            writer.writerow([label, n, algo_name, f"{elapsed:.6f}", "Completed"])
            file.flush()

    print("\nAll remaining 10^6 algorithms finished and saved to results.csv!")


if __name__ == "__main__":
    main()