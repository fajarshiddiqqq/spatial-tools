import tkinter as tk
from tkinter import filedialog, messagebox
import geojson
from shapely.geometry import shape, GeometryCollection
import pyperclip
import os

def run_tool():
    """Entry point for the main app to launch this tool"""
    GeoJSONToWKTTool()

class GeoJSONToWKTTool:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("GeoJSON to WKT Converter")
        self.window.geometry("800x800")
        self.window.resizable(True, True)

        # SET TOOL ICON (SAME ICON)
        icon_path = os.path.join(os.path.dirname(__file__), '../others/icon.png')
        if os.path.exists(icon_path):
            self.window.iconphoto(True, tk.PhotoImage(file=icon_path))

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

        input_frame = tk.LabelFrame(main_frame, text="Input GeoJSON", font=("Arial", 12, "bold"))
        input_frame.pack(fill="both", expand=True, pady=(0, 10))

        tk.Label(input_frame, text="Paste GeoJSON or Select File:", font=("Arial", 10)).pack(anchor="w", padx=5, pady=(5, 0))

        self.input_text = tk.Text(input_frame, height=10, width=10, wrap="word", font=("Consolas", 10))
        scrollbar_input = tk.Scrollbar(input_frame, orient="vertical", command=self.input_text.yview)
        self.input_text.configure(yscrollcommand=scrollbar_input.set)

        self.input_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar_input.pack(side="right", fill="y", pady=5)

        btn_frame = tk.Frame(input_frame)
        btn_frame.pack(fill="x", padx=5, pady=(5,10))

        self.file_path = tk.StringVar()
        self.file_label = tk.Label(btn_frame, text="No file selected", font=("Arial", 9))
        self.file_label.pack(side="left", padx=(0,10))

        tk.Button(btn_frame, text="Select GeoJSON File",
                command=self.select_file, bg="#FF9800", fg="white", font=("Arial", 10)).pack(side="left", padx=(0,10))

        tk.Button(btn_frame, text="Convert to WKT",
                command=self.convert_to_wkt, bg="#2196F3", fg="white", font=("Arial", 10, "bold")).pack(side="left")

        output_frame = tk.LabelFrame(main_frame, text="WKT Output", font=("Arial", 12, "bold"))
        output_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.output_text = tk.Text(output_frame, height=10, width=10, wrap="word", font=("Consolas", 10))
        scrollbar_output = tk.Scrollbar(output_frame, orient="vertical", command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar_output.set)

        self.output_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar_output.pack(side="right", fill="y", pady=5)

        tk.Button(output_frame, text="Copy WKT to Clipboard",
                command=self.copy_to_clipboard, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

    def select_file(self):
        file = filedialog.askopenfilename(
            filetypes=[("GeoJSON files", "*.geojson *.json"), ("All files", "*.*")]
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

    def convert_to_wkt(self):
        try:
            geojson_str = self.input_text.get("1.0", tk.END).strip()
            if not geojson_str and self.file_path.get():
                with open(self.file_path.get(), 'r') as f:
                    geojson_str = f.read()

            if not geojson_str:
                messagebox.showerror("Error", "Please provide GeoJSON input or select a file.")
                return

            # PARSE GeoJSON
            geojson_obj = geojson.loads(geojson_str)
            
            if not geojson_obj.is_valid:
                messagebox.showerror("Error", "Invalid GeoJSON format.")
                return

            geometries = []

            # COLLECT ALL GEOMETRIES
            if geojson_obj.type == "FeatureCollection":
                for feature in geojson_obj.features:
                    if feature.geometry:
                        geom = shape(feature.geometry)
                        geometries.append(geom)
            
            elif geojson_obj.type == "Feature":
                if geojson_obj.geometry:
                    geom = shape(geojson_obj.geometry)
                    geometries.append(geom)
            
            else:  # DIRECT GEOMETRY
                geom = shape(geojson_obj)
                geometries.append(geom)

            # CONVERT TO WKT
            if len(geometries) == 0:
                wkt_str = "NO GEOMETRY FOUND"
            elif len(geometries) == 1:
                wkt_str = geometries[0].wkt
            else:
                # MULTIPLE GEOMETRIES → GEOMETRYCOLLECTION (FIXED!)
                geom_collection = GeometryCollection(geometries)
                wkt_str = geom_collection.wkt

            # OUTPUT RESULT
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", wkt_str)
            
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")

    def copy_to_clipboard(self):
        wkt_str = self.output_text.get("1.0", tk.END).strip()
        if wkt_str:
            pyperclip.copy(wkt_str)
            messagebox.showinfo("Success", "WKT copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No WKT output to copy.")

if __name__ == "__main__":
    run_tool()