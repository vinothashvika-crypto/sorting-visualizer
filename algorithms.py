"""Sorting algorithms written as generators.

Each algorithm sorts the list in place and yields an event after every step, so the
visualizer can animate it:
    ("compare", i, j)  two positions are being compared
    ("swap", i, j)     two positions were swapped
    ("set", i, value)  position i was overwritten (used by merge sort)
"""
from __future__ import annotations

from typing import Callable, Iterator

Event = tuple
Algorithm = Callable[[list], Iterator[Event]]


def bubble_sort(a: list) -> Iterator[Event]:
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            yield ("compare", j, j + 1)
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                yield ("swap", j, j + 1)
                swapped = True
        if not swapped:  # already sorted: stop early
            return


def selection_sort(a: list) -> Iterator[Event]:
    n = len(a)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            yield ("compare", smallest, j)
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            yield ("swap", i, smallest)


def insertion_sort(a: list) -> Iterator[Event]:
    for i in range(1, len(a)):
        j = i
        while j > 0:
            yield ("compare", j - 1, j)
            if a[j - 1] <= a[j]:
                break
            a[j - 1], a[j] = a[j], a[j - 1]
            yield ("swap", j - 1, j)
            j -= 1


def merge_sort(a: list, lo: int = 0, hi: int | None = None) -> Iterator[Event]:
    if hi is None:
        hi = len(a)
    if hi - lo <= 1:
        return
    mid = (lo + hi) // 2
    yield from merge_sort(a, lo, mid)
    yield from merge_sort(a, mid, hi)
    merged = []
    i, j = lo, mid
    while i < mid and j < hi:
        yield ("compare", i, j)
        if a[i] <= a[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(a[j])
            j += 1
    merged.extend(a[i:mid])
    merged.extend(a[j:hi])
    for k, value in enumerate(merged):
        a[lo + k] = value
        yield ("set", lo + k, value)


def quick_sort(a: list, lo: int = 0, hi: int | None = None) -> Iterator[Event]:
    if hi is None:
        hi = len(a) - 1
    if lo >= hi:
        return
    # Use the middle element as the pivot so already-sorted input isn't the worst case.
    mid = (lo + hi) // 2
    a[mid], a[hi] = a[hi], a[mid]
    yield ("swap", mid, hi)
    pivot = a[hi]
    store = lo
    for j in range(lo, hi):
        yield ("compare", j, hi)
        if a[j] < pivot:
            a[store], a[j] = a[j], a[store]
            yield ("swap", store, j)
            store += 1
    a[store], a[hi] = a[hi], a[store]
    yield ("swap", store, hi)
    yield from quick_sort(a, lo, store - 1)
    yield from quick_sort(a, store + 1, hi)


def heap_sort(a: list) -> Iterator[Event]:
    n = len(a)

    def sift_down(root: int, end: int) -> Iterator[Event]:
        while 2 * root + 1 < end:
            child = 2 * root + 1
            if child + 1 < end:
                yield ("compare", child, child + 1)
                if a[child] < a[child + 1]:
                    child += 1
            yield ("compare", root, child)
            if a[root] >= a[child]:
                return
            a[root], a[child] = a[child], a[root]
            yield ("swap", root, child)
            root = child

    for start in range(n // 2 - 1, -1, -1):  # turn the list into a max-heap
        yield from sift_down(start, n)
    for end in range(n - 1, 0, -1):  # move the largest item to the end, then repair the heap
        a[0], a[end] = a[end], a[0]
        yield ("swap", 0, end)
        yield from sift_down(0, end)


ALGORITHMS: dict[str, tuple[Algorithm, str]] = {
    "Bubble sort": (bubble_sort, "O(n²)"),
    "Selection sort": (selection_sort, "O(n²)"),
    "Insertion sort": (insertion_sort, "O(n²)"),
    "Merge sort": (merge_sort, "O(n log n)"),
    "Quick sort": (quick_sort, "O(n log n) average"),
    "Heap sort": (heap_sort, "O(n log n)"),
}
