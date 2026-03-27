import sys 
import time 

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def mergesort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return merge(left, right)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quicksort(arr, low, high): 
    if low < high: 
        pi = partition(arr, low, high)
        quicksort(arr, low, pi-1)
        quicksort(arr, pi+1, high)


def median_of_five(arr, low, high):
    size = high - low + 1
    if size < 5:
        return arr[high]
    indices = [
        low,
        low + size // 4,
        low + size // 2,
        low + (3 * size) // 4,
        high
    ]

    values = [arr[i] for i in indices]
    values.sort()
    return values[2]


def partition_novel(arr, low, high):
    pivot_value = median_of_five(arr, low, high)
    pivot_index = median_of_five(arr, low, high + 1)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    return partition(arr, low, high)

def quicksort_novel(arr, low, high):
    if low < high:
        pi = partition_novel(arr, low, high)
        quicksort_novel(arr, low, pi-1)
        quicksort_novel(arr, pi+1, high)

def read_input(file_name):
    with open(file_name, 'r') as f:
        return list(map(int, f.read().split()))

def write_output(file_name, arr):
    with open(file_name, 'w') as f:
        f.write(" ".join(map(str, arr)))

def main():
    if len(sys.argv) != 4:
        print("Usage: python sorting.py <algorithm> <input_file> <output_file>")
        return

    algorithm = sys.argv[1]
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    arr = read_input(input_file)

    start = time.time()

    if algorithm == "mergesort":
        arr = mergesort(arr)

    elif algorithm == "quicksort":
        quicksort(arr, 0, len(arr) - 1)

    elif algorithm == "quicksort_variant":
        quicksort_novel(arr, 0, len(arr) - 1)

    else:
        print("Invalid algorithm")
        return

    end = time.time()

    write_output(output_file, arr)

    print(f"Sorted using {algorithm} in {end - start:.6f} seconds")


if __name__ == "__main__":
    main()