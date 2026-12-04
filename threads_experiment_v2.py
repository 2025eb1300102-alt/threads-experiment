"""Mission 3, Option 2: Can multiple threads make a program faster?

Compares sequential vs threaded execution for two kinds of work:
  1. CPU-bound task: count primes below N (pure calculation).
  2. I/O-bound task: wait 0.5 s per job (like waiting for a download).
Each test is repeated REPEATS times, alternating sequential and threaded runs (v2). Results are printed and saved to results.csv.
"""
import csv
import os
import platform
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor

JOBS = 4            # how many identical jobs to run
WORKERS = 4         # threads used in the threaded version
REPEATS = 7         # repeat each measurement (v2: more repeats)
PRIME_LIMIT = 150_000
WAIT_SECONDS = 0.5


def count_primes(limit):
    """CPU-bound: count primes below limit using trial division."""
    count = 0
    for n in range(2, limit):
        is_prime = True
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count


def fake_download(seconds):
    """I/O-bound: the thread just waits, like waiting for a network reply."""
    time.sleep(seconds)
    return seconds


def run_sequential(func, arg):
    return [func(arg) for _ in range(JOBS)]


def run_threaded(func, arg):
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(func, [arg] * JOBS))


def timed(runner, func, arg):
    start = time.perf_counter()
    runner(func, arg)
    return time.perf_counter() - start


def main():
    print("Where this ran:", platform.platform())
    print("Python:", sys.version.split()[0], "| CPU count seen by Python:", os.cpu_count())
    print("GIL enabled:", getattr(sys, "_is_gil_enabled", lambda: "unknown")())
    print(f"JOBS={JOBS}, WORKERS={WORKERS}, REPEATS={REPEATS}\n")

    tests = [
        ("CPU-bound (primes)", count_primes, PRIME_LIMIT),
        ("I/O-bound (wait)", fake_download, WAIT_SECONDS),
    ]
    rows = []
    for name, func, arg in tests:
        for run in range(1, REPEATS + 1):
            # v2: alternate the two methods so slow/fast periods on a shared machine hit both equally
            for method, runner in (("sequential", run_sequential), ("threaded", run_threaded)):
                seconds = timed(runner, func, arg)
                rows.append([name, method, run, round(seconds, 4)])
                print(f"{name:20s} {method:10s} run {run}: {seconds:.3f} s")

    print("\nMedian times and speedup (sequential / threaded):")
    for name, _, _ in tests:
        med = {m: statistics.median(r[3] for r in rows if r[0] == name and r[1] == m)
               for m in ("sequential", "threaded")}
        best = {m: min(r[3] for r in rows if r[0] == name and r[1] == m)
                for m in ("sequential", "threaded")}
        print(f"{name:20s} median: seq={med['sequential']:.3f}s thr={med['threaded']:.3f}s "
              f"speedup={med['sequential'] / med['threaded']:.2f}x | "
              f"best: seq={best['sequential']:.3f}s thr={best['threaded']:.3f}s "
              f"speedup={best['sequential'] / best['threaded']:.2f}x")

    with open("results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["task", "method", "run", "seconds"])
        writer.writerows(rows)
    print("\nSaved results.csv")


if __name__ == "__main__":
    main()
