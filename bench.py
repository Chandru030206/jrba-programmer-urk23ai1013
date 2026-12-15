# bench.py - Benchmark list membership, binary_search, and set membership
import random
import time

from algorithms import binary_search

SIZES = [1_000, 10_000, 100_000, 1_000_000]
NUM_LOOKUPS = 500


# AI-assisted (Gemini), checked by me
def benchmark_size(n, rng):
    """Time 500 random lookups on size n for list, binary_search, and set."""
    sorted_list = list(range(n))
    item_set = set(sorted_list)
    targets = [rng.randrange(n * 2) for _ in range(NUM_LOOKUPS)]

    start = time.perf_counter()
    for target in targets:
        _ = target in sorted_list
    list_time = time.perf_counter() - start

    start = time.perf_counter()
    for target in targets:
        binary_search(sorted_list, target)
    bsearch_time = time.perf_counter() - start

    start = time.perf_counter()
    for target in targets:
        _ = target in item_set
    set_time = time.perf_counter() - start

    return list_time, bsearch_time, set_time


def main():
    """Run lookup benchmarks across all configured input sizes."""
    rng = random.Random(42)
    print(f"{'n':>10} | {'x in list (ms)':>15} | {'binary_search (ms)':>18} | {'x in set (ms)':>14}")
    print("-" * 66)
    for n in SIZES:
        list_s, bsearch_s, set_s = benchmark_size(n, rng)
        print(
            f"{n:>10,} | {list_s * 1000:>15.3f} | {bsearch_s * 1000:>18.3f} | {set_s * 1000:>14.3f}"
        )


if __name__ == "__main__":
    main()
