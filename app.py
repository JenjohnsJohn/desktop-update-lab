import json
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox


def transform(value):
    versions = value.split()
    if len(versions) != 2:
        return "enter two versions"
    parsed = []
    for version in versions:
        parts = version.split(".")
        if len(parts) != 3 or any(not p.isascii() or not p.isdecimal() or len(p) > 8 for p in parts):
            return "invalid version"
        parsed.append(list(map(int, parts)))
    old, new = parsed
    if old == new:
        return "current"
    return "available" if new > old else "older offer"


def window(state):
    root = tk.Tk()
    root.title("desktop-update-lab")
    entry = tk.Entry(root, width=55)
    entry.pack(padx=18, pady=10)
    if state.exists():
        entry.insert(0, json.loads(state.read_text(encoding="utf-8"))["input"])
    output = tk.StringVar()
    tk.Label(root, textvariable=output, wraplength=480).pack()

    def save():
        value = entry.get()
        result = transform(value)
        state.write_text(json.dumps({"input": value}), encoding="utf-8")
        output.set(str(result))
        return result

    def export(path):
        result = save()
        with Path(path).open("x", encoding="utf-8") as file:
            json.dump(result, file)

    def choose():
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path:
            try:
                export(path)
            except OSError as error:
                messagebox.showerror("Export failed", str(error))

    tk.Button(root, text="Save", command=save).pack()
    tk.Button(root, text="Export to new file", command=choose).pack(pady=8)

    return root, entry, save, export


if __name__ == "__main__":
    window(Path.home() / ".desktop-update-lab.json")[0].mainloop()
