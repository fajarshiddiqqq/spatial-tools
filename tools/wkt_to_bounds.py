import tkinter as tk
from tkinter import filedialog, messagebox
from shapely.wkt import loads
from shapely.geometry import Polygon
import pyperclip
import os

def run_tool():
    """Entry point for the main app to launch this tool"""
    WKTToBoundsTool()

class WKTToBoundsTool:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("WKT to Bounds Converter")
        self.window.geometry("800x800")
        self.window.resizable(True, True)

        self.center_window()
        self.create_widgets()

    def center_window(self):
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (800 // 2)
        y = (self.window.winfo_screenheight() // 2) - (800 // 2)
        self.window.geometry(f"800x800+{x}+{y}")

    def create_widgets(self):
        main_frame = tk.Frame(self.window)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # INPUT SECTION
        input_frame = tk.LabelFrame(main_frame, text="Input WKT", font=("Arial", 12, "bold"))
        input_frame.pack(fill="both", expand=True, pady=(0, 10))

        tk.Label(input_frame, text="Paste WKT or Select File:", font=("Arial", 10)).pack(anchor="w", padx=5, pady=(5, 0))

        self.input_text = tk.Text(input_frame, height=10, width=10, wrap="word", font=("Consolas", 10))
        scrollbar_input = tk.Scrollbar(input_frame, orient="vertical", command=self.input_text.yview)
        self.input_text.configure(yscrollcommand=scrollbar_input.set)

        self.input_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar_input.pack(side="right", fill="y", pady=5)

        btn_frame = tk.Frame(input_frame)
        btn_frame.pack(fill="x", padx=5, pady=(5,10))

        tk.Button(btn_frame, text="Convert to Bounds",
                command=self.convert_to_bounds, bg="#2196F3", fg="white", font=("Arial", 10, "bold")).pack(side="left")

        # OUTPUT SECTION
        output_frame = tk.LabelFrame(main_frame, text="Bounds Output (Square Polygon)", font=("Arial", 12, "bold"))
        output_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.output_text = tk.Text(output_frame, height=10, width=10, wrap="word", font=("Consolas", 10))
        scrollbar_output = tk.Scrollbar(output_frame, orient="vertical", command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar_output.set)

        self.output_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar_output.pack(side="right", fill="y", pady=5)

        tk.Button(output_frame, text="Copy Bounds to Clipboard",
                command=self.copy_to_clipboard, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

    def select_file(self):
        file = filedialog.askopenfilename(
            filetypes=[("WKT files", "*.wkt *.txt"), ("All files", "*.*")]
        )
        if file:
            self.file_path.set(file)
            self.file_label.config(text=f"Selected: {os.path.basename(file)}")
            try:
                with open(file, 'r') as f:
                    content = f.read()
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", content)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read file: {str(e)}")

    def convert_to_bounds(self):
        try:
            wkt_str = self.input_text.get("1.0", tk.END).strip()
            if not wkt_str and self.file_path.get():
                with open(self.file_path.get(), 'r') as f:
                    wkt_str = f.read().strip()

            if not wkt_str:
                messagebox.showerror("Error", "Please provide WKT input or select a file.")
                return

            # PARSE WKT
            geom = loads(wkt_str)
            
            # GET BOUNDS (minx, miny, maxx, maxy)
            minx, miny, maxx, maxy = geom.bounds
            
            # CREATE SQUARE BOUNDING BOX POLYGON
            bounds_polygon = Polygon([
                (minx, miny),  # Bottom Left
                (maxx, miny),  # Bottom Right
                (maxx, maxy),  # Top Right
                (minx, maxy),  # Top Left
                (minx, miny)   # Close polygon
            ])
            
            # FORMAT AS WKT
            bounds_wkt = bounds_polygon.wkt
            
            # OUTPUT RESULT
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", bounds_wkt)
            
            # SHOW SUMMARY
            summary = f"Bounds: [{minx:.6f}, {miny:.6f}, {maxx:.6f}, {maxy:.6f}]\n{bounds_wkt}"
            print(f"Converted WKT bounds: {summary}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")

    def copy_to_clipboard(self):
        wkt_str = self.output_text.get("1.0", tk.END).strip()
        if wkt_str:
            pyperclip.copy(wkt_str)
            messagebox.showinfo("Success", "Bounds WKT copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No bounds output to copy.")

if __name__ == "__main__":
    run_tool()
