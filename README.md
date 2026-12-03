# Sorting Visualizer

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-3776AB?style=flat)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen?style=flat)

Watch six sorting algorithms work step by step as animated bars. You see every comparison and every swap.

## Features

- **6 algorithms:** bubble, selection, insertion, merge, quick and heap sort
- Red bars are being compared and yellow bars are being written. Green means sorted.
- Live counters for comparisons and writes, plus each algorithm's time complexity
- Sliders for the number of bars (10–150) and the animation speed
- Pause and resume at any time

## How to run

```bash
python3 visualizer.py
```

Choose an algorithm, press **Start**, and try the same shuffle with different algorithms to compare them.

> **macOS note:** if the window is blank, install Python from [python.org](https://www.python.org/downloads/). The Python that comes with macOS has an old Tk version.

## How it works

Each algorithm in `algorithms.py` is a Python **generator**. It sorts the list in place and pauses with `yield` after every comparison or swap:

```python
def bubble_sort(a):
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            yield ("compare", j, j + 1)
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                yield ("swap", j, j + 1)
```

The window calls `next()` on the generator from a Tkinter `after()` loop and recolours only the bars that changed. The algorithms know nothing about the GUI, so they are tested on their own.

| Algorithm | Time (average) | Extra memory | Stable |
|---|---|---|---|
| Bubble sort | O(n²) | O(1) | Yes |
| Selection sort | O(n²) | O(1) | No |
| Insertion sort | O(n²) | O(1) | Yes |
| Merge sort | O(n log n) | O(n) | Yes |
| Quick sort | O(n log n) | O(log n) | No |
| Heap sort | O(n log n) | O(1) | No |

## Running the tests

```bash
python3 -m unittest -v
```
