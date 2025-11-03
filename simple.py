import random
import time
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------
# Deterministic: Median of Medians
# -------------------------
def _insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def median_of_medians(arr):
    """Find approximate median deterministically."""
    if len(arr) <= 5:
        _insertion_sort(arr)
        return arr[len(arr)//2]
    medians = []
    for i in range(0, len(arr), 5):
        group = arr[i:i+5]
        _insertion_sort(group)
        medians.append(group[len(group)//2])
    return median_of_medians(medians)

def deterministic_select(arr, k):
    """Select k-th smallest using Median of Medians."""
    if not 0 <= k < len(arr):
        raise IndexError("k out of range")
    while True:
        if len(arr) <= 10:
            _insertion_sort(arr)
            return arr[k]
        pivot = median_of_medians(arr[:])
        lows, highs, pivots = [], [], []
        for x in arr:
            if x < pivot:
                lows.append(x)
            elif x > pivot:
                highs.append(x)
            else:
                pivots.append(x)
        if k < len(lows):
            arr = lows
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            k -= len(lows) + len(pivots)
            arr = highs

# -------------------------
# Randomized Quickselect
# -------------------------
def quickselect_randomized(arr, k):
    """Randomized Quickselect algorithm (expected O(n))."""
    if not 0 <= k < len(arr):
        raise IndexError("k out of range")
    while True:
        if len(arr) <= 10:
            _insertion_sort(arr)
            return arr[k]
        pivot = random.choice(arr)
        lows, highs, pivots = [], [], []
        for x in arr:
            if x < pivot:
                lows.append(x)
            elif x > pivot:
                highs.append(x)
            else:
                pivots.append(x)
        if k < len(lows):
            arr = lows
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            k -= len(lows) + len(pivots)
            arr = highs

# -------------------------
# Performance Benchmarking
# -------------------------
def generate_input(dist, n, seed=42):
    random.seed(seed)
    if dist == "random":
        return random.sample(range(n*3), n)
    elif dist == "sorted":
        return list(range(n))
    elif dist == "reverse":
        return list(range(n, 0, -1))
    elif dist == "duplicates":
        return [random.randint(0, 50) for _ in range(n)]
    else:
        raise ValueError("Unknown distribution")

def measure_time(func, arr, k, trials=3):
    times = []
    for _ in range(trials):
        a_copy = arr[:]
        start = time.perf_counter()
        _ = func(a_copy, k)
        end = time.perf_counter()
        times.append(end - start)
    return np.mean(times)

def run_analysis(sizes, distributions, trials=3):
    results = []
    for dist in distributions:
        for n in sizes:
            arr = generate_input(dist, n)
            k = n // 2
            t_det = measure_time(deterministic_select, arr, k, trials)
            t_rand = measure_time(quickselect_randomized, arr, k, trials)
            results.append({"n": n, "distribution": dist, "algorithm": "Deterministic", "time": t_det})
            results.append({"n": n, "distribution": dist, "algorithm": "Randomized", "time": t_rand})
            print(f"{dist} n={n}: det={t_det:.4f}s, rand={t_rand:.4f}s")
    return pd.DataFrame(results)

def plot_results(df):
    plt.figure(figsize=(10, 6))
    for dist in df['distribution'].unique():
        subset = df[df['distribution'] == dist]
        for algo in subset['algorithm'].unique():
            sub = subset[subset['algorithm'] == algo]
            plt.plot(sub['n'], sub['time'], marker='o', label=f"{dist}-{algo}")
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel("Input Size (n)")
    plt.ylabel("Runtime (seconds)")
    plt.title("Empirical Runtime: Deterministic vs Randomized Selection")
    plt.legend()
    plt.grid(True, which="both", ls="--", lw=0.5)
    plt.tight_layout()
    plt.savefig("selection_runtime_plot.png")
    plt.show()

# -------------------------
# Run the experiment
# -------------------------
if __name__ == "__main__":
    sizes = [2000, 5000, 10000, 20000, 40000]
    distributions = ["random", "sorted", "reverse", "duplicates"]
    df = run_analysis(sizes, distributions, trials=3)
    print("\nRuntime Table:\n", df)
    df.to_csv("selection_runtime_table.csv", index=False)
    plot_results(df)