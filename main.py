import tkinter as tk
from tkinter import messagebox
import os
import sys

# Add tools directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "tools"))


class SpatialToolsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Spatial Tools - Home")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # SET ICON
        icon_path = os.path.join(os.path.dirname(__file__), 'others/icon.png')
        if os.path.exists(icon_path):
            self.root.iconphoto(True, tk.PhotoImage(file=icon_path))

        self.create_menu()

    def create_menu(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        title = tk.Label(self.root, text="Spatial Tools", font=("Arial", 20, "bold"))
        title.pack(pady=20)

        tools_frame = tk.Frame(self.root)
        tools_frame.pack(pady=20, padx=20, fill="both", expand=True)

        tools = self.get_available_tools()

        if not tools:
            tk.Label(
                tools_frame, text="No tools available yet!", font=("Arial", 12)
            ).pack(pady=20)
            return

        for tool_name, tool_module in tools.items():
            btn = tk.Button(
                tools_frame,
                text=f"{tool_name}",
                font=("Arial", 12),
                bg="#4CAF50",
                fg="white",
                width=30,
                height=2,
                command=lambda m=tool_module: self.open_tool(m),
            )
            btn.pack(pady=10, padx=20, fill="x")

    def get_available_tools(self):
        tools_dir = os.path.join(os.path.dirname(__file__), "tools")
        tools = {}

        if not os.path.exists(tools_dir):
            return tools

        files = os.listdir(tools_dir)

        for filename in files:
            if filename.endswith(".py") and filename != "__init__.py":
                tool_name = filename[:-3].replace("_", " ").title()
                module_name = filename[:-3]

                try:
                    module = __import__(module_name)

                    if hasattr(module, "run_tool"):
                        tools[tool_name] = module
                    else:
                        print(f"NO run_tool() in {module_name}")

                except ImportError as e:
                    print(f"IMPORT ERROR for {module_name}: {e}")
                except Exception as e:
                    print(f"OTHER ERROR for {module_name}: {e}")

        return tools

    def open_tool(self, tool_module):
        try:
            tool_module.run_tool()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open tool: {str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SpatialToolsApp(root)
    root.mainloop()
