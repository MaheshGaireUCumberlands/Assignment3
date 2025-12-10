from typing import List

def _partition_first(arr: List[int], low: int, high: int) -> int:
    pivot = arr[low]
    i = low + 1
    j = high
    while True:
        while i <= j and arr[i] <= pivot:
            i += 1
        while i <= j and arr[j] > pivot:
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break
    arr[low], arr[j] = arr[j], arr[low]
    return j

def deterministic_quicksort(arr: List[int], low: int = None, high: int = None) -> None:
    if low is None and high is None:
        low, high = 0, len(arr)-1
    if low < high:
        p = _partition_first(arr, low, high)
        deterministic_quicksort(arr, low, p-1)
        deterministic_quicksort(arr, p+1, high)

if __name__ == "__main__":
    import random
    arr = [random.randint(0,100) for _ in range(20)]
    print("Before:", arr)
    deterministic_quicksort(arr)
    print("After: ", arr)
