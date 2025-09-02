import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext
import csv
import os

try:
    import openpyxl
except ImportError:
    openpyxl = None

def rgb_to_lab(r, g, b):
    def pivot_rgb(c):
        c = c / 255.0
        return ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92

    r, g, b = map(pivot_rgb, (r, g, b))

    x = r * 0.4124 + g * 0.3576 + b * 0.1805
    y = r * 0.2126 + g * 0.7152 + b * 0.0722
    z = r * 0.0193 + g * 0.1192 + b * 0.9505

    x /= 0.95047
    y /= 1.00000
    z /= 1.08883

    def pivot_xyz(c):
        return c ** (1/3) if c > 0.008856 else (7.787 * c) + (16 / 116)

    x, y, z = map(pivot_xyz, (x, y, z))

    l = (116 * y) - 16
    a = 500 * (x - y)
    b = 200 * (y - z)
    return (l, a, b)

def convert_single():
    try:
        r = int(entry_r.get())
        g = int(entry_g.get())
        b = int(entry_b.get())
        if not all(0 <= v <= 255 for v in (r, g, b)):
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "R, G, B must be integers in 0-255.")
        return
    l, a_, b_ = rgb_to_lab(r, g, b)
    result_var.set(f"L*: {l:.4f}, a*: {a_:.4f}, b*: {b_:.4f}")

def convert_bulk_text():
    text = text_input.get("1.0", tk.END).strip()
    lines = text.splitlines()
    results = []
    for idx, line in enumerate(lines, 1):
        parts = [p.strip() for p in line.replace(',', ' ').split()]
        if len(parts) != 3:
            results.append(f"Line {idx}: Invalid input")
            continue
        try:
            r, g, b = map(int, parts)
            if not all(0 <= v <= 255 for v in (r, g, b)):
                raise ValueError
            l, a_, b_ = rgb_to_lab(r, g, b)
            results.append(f"{r},{g},{b} -> {l:.4f},{a_:.4f},{b_:.4f}")
        except Exception:
            results.append(f"Line {idx}: Invalid input")
    text_output.config(state=tk.NORMAL)
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, "\n".join(results))
    text_output.config(state=tk.DISABLED)

def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")])
    if not file_path:
        return
    ext = os.path.splitext(file_path)[1].lower()
    rows = []
    if ext == ".csv":
        with open(file_path, newline='') as f:
            reader = csv.reader(f)
            rows = list(reader)
    elif ext == ".xlsx":
        if openpyxl is None:
            messagebox.showerror("Error", "openpyxl is required for Excel files.")
            return
        wb = openpyxl.load_workbook(file_path)
        ws = wb.active
        rows = [[cell.value for cell in row] for row in ws.iter_rows()]
    else:
        messagebox.showerror("Error", "Unsupported file type.")
        return

    results = []
    for idx, row in enumerate(rows, 1):
        if len(row) < 3:
            results.append(f"Row {idx}: Invalid input")
            continue
        try:
            r, g, b = map(int, row[:3])
            if not all(0 <= v <= 255 for v in (r, g, b)):
                raise ValueError
            l, a_, b_ = rgb_to_lab(r, g, b)
            results.append([r, g, b, round(l, 4), round(a_, 4), round(b_, 4)])
        except Exception:
            results.append([*row[:3], "Invalid"])
    save_file(results, ext)

def save_file(results, ext):
    save_path = filedialog.asksaveasfilename(
        defaultextension=ext,
        filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")])
    if not save_path:
        return
    if save_path.endswith(".csv"):
        with open(save_path, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["R", "G", "B", "L*", "a*", "b*"])
            for row in results:
                writer.writerow(row)
    elif save_path.endswith(".xlsx"):
        if openpyxl is None:
            messagebox.showerror("Error", "openpyxl is required for Excel files.")
            return
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["R", "G", "B", "L*", "a*", "b*"])
        for row in results:
            ws.append(row)
        wb.save(save_path)
    messagebox.showinfo("Done", f"Results saved to {save_path}")

root = tk.Tk()
root.title("RGB to LAB Converter")

# Single conversion
frame_single = tk.LabelFrame(root, text="Single RGB Input", padx=10, pady=10)
frame_single.grid(row=0, column=0, sticky="ew", padx=10, pady=5)

tk.Label(frame_single, text="R (0-255):").grid(row=0, column=0)
entry_r = tk.Entry(frame_single, width=5)
entry_r.grid(row=0, column=1)
tk.Label(frame_single, text="G (0-255):").grid(row=0, column=2)
entry_g = tk.Entry(frame_single, width=5)
entry_g.grid(row=0, column=3)
tk.Label(frame_single, text="B (0-255):").grid(row=0, column=4)
entry_b = tk.Entry(frame_single, width=5)
entry_b.grid(row=0, column=5)
tk.Button(frame_single, text="Convert", command=convert_single).grid(row=0, column=6, padx=5)
result_var = tk.StringVar()
tk.Label(frame_single, textvariable=result_var, font=("Arial", 12)).grid(row=1, column=0, columnspan=7, pady=5)

# Bulk conversion (copy-paste)
frame_bulk = tk.LabelFrame(root, text="Bulk RGB Input (copy-paste, one RGB per line, comma or space separated)", padx=10, pady=10)
frame_bulk.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
text_input = scrolledtext.ScrolledText(frame_bulk, width=50, height=5)
text_input.grid(row=0, column=0, columnspan=2)
tk.Button(frame_bulk, text="Convert Bulk", command=convert_bulk_text).grid(row=1, column=0, pady=5, sticky="w")
text_output = scrolledtext.ScrolledText(frame_bulk, width=50, height=5, state=tk.DISABLED)
text_output.grid(row=2, column=0, columnspan=2, pady=5)

# File conversion
frame_file = tk.LabelFrame(root, text="File Conversion (CSV/XLSX)", padx=10, pady=10)
frame_file.grid(row=2, column=0, sticky="ew", padx=10, pady=5)
tk.Button(frame_file, text="Open CSV/XLSX File", command=open_file).grid(row=0, column=0, pady=5)

root.mainloop()