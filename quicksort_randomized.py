import random
from typing import List

def _partition(arr: List[int], low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

def randomized_quicksort(arr: List[int], low: int = None, high: int = None) -> None:
    if low is None and high is None:
        low, high = 0, len(arr)-1
    if low < high:
        # choose random pivot by swapping a random element with last element
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        p = _partition(arr, low, high)
        randomized_quicksort(arr, low, p-1)
        randomized_quicksort(arr, p+1, high)

if __name__ == "__main__":
    import random
    n = 20
    arr = [random.randint(0, 100) for _ in range(n)]
    print("Before:", arr)
    randomized_quicksort(arr)
    print("After: ", arr)
