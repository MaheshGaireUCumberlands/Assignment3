import time
import random
from quicksort_randomized import randomized_quicksort
from quicksort_deterministic import deterministic_quicksort
import statistics

def generate_array(n, distribution="random"):
    if distribution == "random":
        return [random.randint(0, 10**6) for _ in range(n)]
    elif distribution == "sorted":
        return list(range(n))
    elif distribution == "reversed":
        return list(range(n, 0, -1))
    elif distribution == "repeated":
        # repeated values
        return [random.choice([1,2,3,4,5]) for _ in range(n)]
    else:
        raise ValueError("Unknown distribution")

def time_sort(func, arr):
    a = list(arr)
    start = time.perf_counter()
    func(a)
    end = time.perf_counter()
    return end - start

def run_benchmarks(sizes=[500, 2000, 5000], distributions=None, trials=3):
    if distributions is None:
        distributions = ["random", "sorted", "reversed", "repeated"]
    results = []
    for dist in distributions:
        for n in sizes:
            times_rand = []
            times_det = []
            for _ in range(trials):
                arr = generate_array(n, dist)
                times_rand.append(time_sort(randomized_quicksort, arr))
                times_det.append(time_sort(deterministic_quicksort, arr))
            results.append({
                "distribution": dist,
                "n": n,
                "rand_mean": statistics.mean(times_rand),
                "rand_std": statistics.stdev(times_rand) if len(times_rand)>1 else 0.0,
                "det_mean": statistics.mean(times_det),
                "det_std": statistics.stdev(times_det) if len(times_det)>1 else 0.0,
            })
            print(f"{dist:8} n={n:6} randomized={results[-1]['rand_mean']:.6f}s deterministic={results[-1]['det_mean']:.6f}s")
    return results

if __name__ == "__main__":
    run_benchmarks()
