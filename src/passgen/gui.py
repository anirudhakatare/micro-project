"""Tkinter GUI."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from .core import MAX_LENGTH, MIN_LENGTH, Options, generate, strength_label


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Password Generator")
        self.geometry("420x470")
        self.resizable(False, False)

        self.length_var = tk.IntVar(value=16)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        self.ambig_var = tk.BooleanVar(value=False)
        self.password_var = tk.StringVar()
        self.strength_var = tk.StringVar(value="Strength: -")

        self._build_ui()
        self.generate()

    def _build_ui(self) -> None:
        pad = {"padx": 16, "pady": 6}
        ttk.Label(self, text="Password Generator", font=("Segoe UI", 16, "bold")).pack(pady=(16, 4))

        ttk.Entry(self, textvariable=self.password_var, font=("Consolas", 13),
                  justify="center", state="readonly").pack(fill="x", ipady=6, **pad)

        self.strength_bar = ttk.Progressbar(self, maximum=100, length=380)
        self.strength_bar.pack(**pad)
        ttk.Label(self, textvariable=self.strength_var).pack()

        frame = ttk.LabelFrame(self, text="Length")
        frame.pack(fill="x", **pad)
        self.length_label = ttk.Label(frame, width=3, text=str(self.length_var.get()))
        self.length_label.pack(side="right", padx=8)
        scale = ttk.Scale(frame, from_=MIN_LENGTH, to=MAX_LENGTH, orient="horizontal",
                          command=self._on_slide)
        scale.pack(side="left", fill="x", expand=True, padx=8, pady=8)
        scale.set(self.length_var.get())

        opts = ttk.LabelFrame(self, text="Characters")
        opts.pack(fill="x", **pad)
        for text, var in [
            ("Uppercase (A-Z)", self.upper_var),
            ("Lowercase (a-z)", self.lower_var),
            ("Digits (0-9)", self.digits_var),
            ("Symbols (!@#$...)", self.symbols_var),
            ("Exclude look-alikes (O, 0, l, 1, I)", self.ambig_var),
        ]:
            ttk.Checkbutton(opts, text=text, variable=var).pack(anchor="w", padx=10, pady=2)

        btns = ttk.Frame(self)
        btns.pack(pady=12)
        ttk.Button(btns, text="Generate", command=self.generate).pack(side="left", padx=6)
        ttk.Button(btns, text="Copy", command=self.copy).pack(side="left", padx=6)

        self.status = ttk.Label(self, text="", foreground="gray")
        self.status.pack()

    def _on_slide(self, value: str) -> None:
        self.length_var.set(int(float(value)))
        self.length_label.config(text=str(self.length_var.get()))

    def generate(self) -> None:
        opts = Options(self.length_var.get(), self.upper_var.get(), self.lower_var.get(),
                       self.digits_var.get(), self.symbols_var.get(), self.ambig_var.get())
        try:
            result = generate(opts)
        except ValueError as e:
            messagebox.showwarning("Cannot generate", str(e))
            return
        self.password_var.set(result.password)
        label, score = strength_label(result.entropy_bits)
        self.strength_var.set(f"Strength: {label} ({result.entropy_bits:.0f} bits)")
        self.strength_bar["value"] = score
        self.status.config(text="")

    def copy(self) -> None:
        pwd = self.password_var.get()
        if pwd:
            self.clipboard_clear()
            self.clipboard_append(pwd)
            self.update()
            self.status.config(text="Copied to clipboard")


def main() -> None:
    App().mainloop()


if __name__ == "__main__":
    main()
