# RGB to LAB Converter

This application provides a simple graphical interface to convert RGB color values to LAB color space. It supports single conversions, bulk conversions (copy-paste), and file-based conversions (CSV/XLSX). The app is built with Python and Tkinter, and can be distributed as a standalone executable.

## Features
- **Single RGB Conversion:** Enter R, G, B values and get the corresponding LAB values.
- **Bulk Conversion:** Paste multiple RGB values (comma or space separated, one per line) and convert them all at once.
- **File Conversion:** Open a CSV or XLSX file containing RGB values, convert them, and save the results to a new file.

---


## How to Use the Executable Program (`labconv.exe`)

### Step-by-Step User Instructions

1. **Locate the Program**
   - After building, find `labconv.exe` in the `dist` or `build` folder of your project.

2. **Start the Program**
   - Double-click `labconv.exe` to open the RGB to LAB Converter window.
   - If Windows shows a security warning, click "More info" and then "Run anyway" (if you trust the source).

3. **Single RGB Conversion**
   - In the "Single RGB Input" section, enter values for R, G, and B (each between 0 and 255).
   - Click the **Convert** button.
   - The converted LAB values will appear below the input fields.

4. **Bulk RGB Conversion**
   - In the "Bulk RGB Input" section, paste multiple RGB values (comma or space separated, one set per line).
     - Example input:
       ```
       255,0,0
       0 255 0
       0,0,255
       ```
   - Click **Convert Bulk**.
   - The results will be displayed in the output box below.

5. **File Conversion (CSV/XLSX)**
   - In the "File Conversion" section, click **Open CSV/XLSX File**.
   - Select a CSV or Excel file with RGB values (first three columns should be R, G, B).
   - The program will process the file and prompt you to save the results as a new CSV or XLSX file.
   - The output file will include the original RGB values and the calculated LAB values.

6. **Exiting the Program**
   - Close the window to exit the application.

**Note:** No installation is required. You can copy `labconv.exe` to any folder and run it directly. If you encounter missing DLL or dependency errors, ensure all files from the `dist` folder are kept together.

---

## Requirements (for running from source)
- Python 3.x
- `tkinter` (usually included with Python)
- `openpyxl` (for Excel file support)

Install dependencies:
```sh
pip install openpyxl
```

Run from source:
```sh
python labconv.py
```

---

## Packaging as an Executable
If you want to create your own `labconv.exe`:
1. Install [PyInstaller](https://pyinstaller.org/):
   ```sh
   pip install pyinstaller
   ```
2. Run:
   ```sh
   pyinstaller --onefile --windowed labconv.py
   ```
3. The executable will be in the `dist` folder.

---

## Notes
- For Excel file support, `openpyxl` must be installed.
- The app only supports RGB values in the range 0-255.
- Output files will include columns: R, G, B, L*, a*, b*.

---

## License
This project is provided as-is for educational and personal use.
