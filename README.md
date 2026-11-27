# Subset Sum: brute force vs dynamic programming

A desktop app that shows, cell by cell, how the dynamic programming solution to Subset Sum fills its table, plus a benchmark that compares it with the brute-force approach.

| Filling the table | Solution found |
|---|---|
| ![DP table while filling](docs/screenshots/filling.png) | ![DP table with the solution path](docs/screenshots/solution.png) |

Subset Sum asks whether some subset of a list of integers `S` adds up exactly to a target `T`. The brute-force version tries all 2ⁿ subsets. The DP version builds an `(n + 1) × (T + 1)` boolean table where `dp[i][j]` is true if some subset of the first `i` numbers sums to `j`. That makes it O(n·T) instead of O(2ⁿ·n).

## What the app does

- You enter `S` and `T` by hand or generate random values.
- The visualizer walks through the DP table one cell at a time. For each cell it highlights the two cells it depends on: "leave" (`dp[i-1][j]`) and "take" (`dp[i-1][j - S[i-1]]`).
- Once the table is full, it traces the path back from `dp[n][T]` and shows which numbers were picked.
- `demo.py` counts the operations and measures the run time of both algorithms. It runs two sweeps (n grows with T fixed at 1001, then T grows with n fixed at 12) and plots the results with matplotlib.

In the benchmark, brute force grows exponentially with n, while DP grows linearly with T:

![Benchmark plots](docs/screenshots/benchmark.png)

The repo also contains the slides from the presentation (`Subset Sum Sequential vs DP.pdf`).

## Tech

Python 3, Tkinter with the [sv-ttk](https://github.com/rdbende/Sun-Valley-ttk-theme) theme, matplotlib.

## Running it

```bash
pip install -r requirements.txt
python main.py      # interactive visualizer
python demo.py      # console demo and benchmark plots
```

## Layout

```
algorithm.py        SubsetSum class: step-by-step DP and solution backtracking
demo.py             sequential and DP versions with operation counters, benchmark
ui.py, main.py      app entry point and window switching
util/
  init_window.py    input screen
  alg_window.py     DP table visualizer
  profiler.py       small operation/time profiler used by the benchmark
  theme.py          fonts and colors
```
