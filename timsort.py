import json
import time
import csv


def insertion_sort(arr, left, right, iteration_counter):
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            iteration_counter[0] += 1
        arr[j + 1] = key
        iteration_counter[0] += 1


def merge(arr, left, mid, right, iteration_counter):
    left_size = mid - left + 1
    right_size = right - mid
    left_arr = arr[left:left + left_size]
    right_arr = arr[mid + 1:mid + 1 + right_size]

    i = j = 0
    k = left
    while i < left_size and j < right_size:
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
        iteration_counter[0] += 1

    while i < left_size:
        arr[k] = left_arr[i]
        i += 1
        k += 1
        iteration_counter[0] += 1

    while j < right_size:
        arr[k] = right_arr[j]
        j += 1
        k += 1
        iteration_counter[0] += 1


def timsort(arr):
    min_run = 32
    iteration_counter = [0]

    n = len(arr)
    for start in range(0, n, min_run):
        end = min(start + min_run - 1, n - 1)
        insertion_sort(arr, start, end, iteration_counter)

    size = min_run
    while size < n:
        for start in range(0, n, 2 * size):
            mid = min(n - 1, start + size - 1)
            end = min((start + 2 * size - 1), (n - 1))
            if mid < end:
                merge(arr, start, mid, end, iteration_counter)
        size = 2 * size

    return iteration_counter[0]


with open('tests.json', 'r') as f:
    tests = json.load(f)

sorted_tests = []
stats = []

for test in tests:
    start_time = time.time()
    iteration_count = timsort(test)
    end_time = time.time()

    elapsed_time = end_time - start_time
    stats.append({
        'size': len(test),
        'iterations': iteration_count,
        'time': elapsed_time
    })
    sorted_tests.append(test)

csv_file_path = 'sorting_stats.csv'
with open(csv_file_path, mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=['size', 'iterations', 'time'])
    writer.writeheader()
    writer.writerows(stats)

print(f"Статистика сохранена в {csv_file_path}")