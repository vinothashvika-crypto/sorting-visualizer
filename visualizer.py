"""Watch sorting algorithms work, one comparison at a time, in a Tkinter window."""
from __future__ import annotations

import random
import tkinter as tk
from tkinter import ttk

from algorithms import ALGORITHMS

WIDTH, HEIGHT = 900, 420
BG, BAR, COMPARE, WRITE, DONE, TEXT = "#111827", "#60a5fa", "#f87171", "#facc15", "#34d399", "#e5e7eb"


class Visualizer:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("Sorting Visualizer")
        root.configure(bg=BG)

        controls = tk.Frame(root, bg=BG)
        controls.pack(fill="x", padx=12, pady=10)
        self.algorithm = tk.StringVar(value="Quick sort")
        ttk.Combobox(controls, textvariable=self.algorithm, values=list(ALGORITHMS), state="readonly",
                     width=16).pack(side="left")
        tk.Label(controls, text="Bars", bg=BG, fg=TEXT).pack(side="left", padx=(16, 4))
        self.size = tk.Scale(controls, from_=10, to=150, orient="horizontal", bg=BG, fg=TEXT,
                             highlightthickness=0)
        self.size.set(60)
        self.size.pack(side="left")
        tk.Label(controls, text="Speed", bg=BG, fg=TEXT).pack(side="left", padx=(16, 4))
        self.speed = tk.Scale(controls, from_=1, to=100, orient="horizontal", bg=BG, fg=TEXT,
                              highlightthickness=0)
        self.speed.set(60)
        self.speed.pack(side="left")
        self.start_button = tk.Button(controls, text="Start", width=8, command=self.toggle)
        self.start_button.pack(side="right")
        tk.Button(controls, text="Shuffle", width=8, command=self.shuffle).pack(side="right", padx=6)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG, highlightthickness=0)
        self.canvas.pack(padx=12)
        self.stats = tk.Label(root, bg=BG, fg=TEXT, font=("Helvetica", 12))
        self.stats.pack(pady=8)

        self.values: list[int] = []
        self.bars: list[int] = []
        self.steps = None
        self.running = False
        self.after_id: str | None = None
        self.highlighted: list[int] = []
        self.shuffle()
        self.size.config(command=lambda _: self.shuffle() if len(self.values) != self.size.get() else None)

    # ----- setup -----
    def shuffle(self) -> None:
        self.stop()
        n = self.size.get()
        self.values = random.sample(range(1, n + 1), n)
        self.steps = None
        self.comparisons = self.writes = 0
        self.canvas.delete("all")
        bar_w = WIDTH / n
        self.bars = [self.canvas.create_rectangle(i * bar_w + 1, 0, (i + 1) * bar_w - 1, HEIGHT, fill=BAR, width=0)
                     for i in range(n)]
        for i in range(n):
            self.redraw_bar(i)
        self.update_stats()

    def redraw_bar(self, i: int, color: str | None = None) -> None:
        n = len(self.values)
        bar_w = WIDTH / n
        top = HEIGHT - self.values[i] / n * (HEIGHT - 10)
        self.canvas.coords(self.bars[i], i * bar_w + 1, top, (i + 1) * bar_w - 1, HEIGHT)
        self.canvas.itemconfig(self.bars[i], fill=color or BAR)

    def update_stats(self, finished: bool = False) -> None:
        name = self.algorithm.get()
        status = "  ✓ sorted" if finished else ""
        self.stats.config(text=f"{name} — {ALGORITHMS[name][1]}    Comparisons: {self.comparisons}    "
                               f"Writes: {self.writes}{status}")

    # ----- animation -----
    def toggle(self) -> None:
        if self.running:
            self.stop()
            return
        if self.steps is None:
            if self.values == sorted(self.values):
                self.shuffle()
            self.steps = ALGORITHMS[self.algorithm.get()][0](self.values)
        self.running = True
        self.start_button.config(text="Pause")
        self.tick()

    def stop(self) -> None:
        self.running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.start_button.config(text="Start")

    def tick(self) -> None:
        if not self.running:
            return
        speed = self.speed.get()
        steps_per_frame = max(1, speed // 10) if speed > 50 else 1
        delay = max(1, int((100 - speed) * 2))
        for i in self.highlighted:
            self.redraw_bar(i)
        self.highlighted = []
        for _ in range(steps_per_frame):
            event = next(self.steps, None)
            if event is None:
                self.finish()
                return
            kind, i, j = event
            if kind == "compare":
                self.comparisons += 1
                self.highlighted += [i, j]
                color = COMPARE
            else:
                self.writes += 1
                self.highlighted += [i] if kind == "set" else [i, j]
                color = WRITE
            for k in self.highlighted[-2:] if kind != "set" else [i]:
                self.redraw_bar(k, color)
        self.update_stats()
        self.after_id = self.root.after(delay, self.tick)

    def finish(self) -> None:
        self.stop()
        self.steps = None
        for i in range(len(self.values)):
            self.redraw_bar(i, DONE)
        self.update_stats(finished=True)


def main() -> None:
    root = tk.Tk()
    Visualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
