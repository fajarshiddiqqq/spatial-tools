# **Spatial Tools** - GIS & Spatial Data Toolkit

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![Downloads](https://img.shields.io/github/downloads/fajarshiddiqqq/spatial-tools/total.svg)](https://github.com/fajarshiddiqqq/spatial-tools)

---

## **Overview**

**Spatial Tools** is a **cross-platform desktop application** built with **Python & Tkinter** for **GIS professionals, developers, and spatial analysts**. 

**Convert, validate, and process** spatial data formats with an **intuitive GUI** - **No coding required**!

### **Key Features**
- **GeoJSON ↔ WKT Conversion** (Single/Multi-Feature)

---

## **Demo**

![Screenshot](others/main_menu.png)

---

## **Installation**

### **Prerequisites**
- **Python 3.7+**
- **pip** (package manager)

### **Quick Install (1 minute)**

```bash
# 1. Clone/Download repository
git clone https://github.com/fajarshiddiqqq/spatial-tools.git
cd spatial-tools

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python main.py
```

### **Manual Install**
```bash
pip install geojson shapely pyperclip
```

---

## **Usage**

### **1. Launch App**
```bash
python main.py
```

### **2. Select Tool**
- Click **"GeoJSON to WKT"**

### **3. Convert Data**
```
1. Select GeoJSON file OR paste JSON
2. Click "Convert to WKT" 
3. Copy WKT → Paste in PostGIS/QGIS/DB
```

### **Example Workflow**
```
Input: FeatureCollection (5 polygons)
Output: GEOMETRYCOLLECTION(POLYGON(...), POLYGON(...), ...)
```

---

## **Project Structure**

```
spatial-tools/
├── main.py                 # Main launcher
├── requirements.txt        # Dependencies
├── README.md              # This file
├── others/                # Other assets
│   ├── main_menu.png
│   └── icon.png
└── tools/
    └── geojson_to_wkt.py  # Conversion tool
```

---

## **Tools Available**

| Tool | Input | Output | Features |
|------|-------|--------|----------|
| **GeoJSON to WKT** | `.geojson`, `.json` | **WKT** | Multi-feature → GeometryCollection |
| **Future Tools** | - | - | Easy to add! |

---

## **Adding New Tools**

**1. Create tool file** in `tools/`:
```python
# tools/my_new_tool.py
def run_tool():
    MyToolWindow()

class MyToolWindow:
    def __init__(self):
        self.window = tk.Toplevel()
        # Your UI code here
```

**2. Restart app** - **Auto-detected!**

---

## **Supported Formats**

### **Input**
- **GeoJSON**: Feature, FeatureCollection, Geometry
- **Files**: `.geojson`, `.json`

### **Output**
- **WKT**: Single geometry or **GeometryCollection**
- **Clipboard**: Ready for PostGIS, QGIS, MySQL, etc.

### **Geometry Types**
- Point, LineString, Polygon
- MultiPoint, MultiLineString, MultiPolygon
- **GeometryCollection** (auto-combined)

---

## **Development**

### **Setup**
```bash
git clone https://github.com/fajarshiddiqqq/spatial-tools.git
cd spatial-tools
pip install -r requirements.txt
```

### **Run**
```bash
python main.py
```

### **Build Executable** (Optional)
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=icon.png main.py
```

--

## **Quick Setup Commands**

```bash
# Save this as setup.sh and run: bash setup.sh
mkdir spatial-tools
cd spatial-tools
# Copy all files from this repo
pip install -r requirements.txt
python main.py
```

---

**Save this as `README.md` in your project root.**

---

## **FINAL SETUP COMMANDS:**

```bash
# 1. Create screenshots folder
mkdir screenshots

# 2. Create requirements.txt
cat > requirements.txt << EOF
geojson
shapely
pyperclip
EOF

# 3. Add your screenshots
# Take 2 screenshots: main_menu.png, geojson_wkt_tool.png

# 4. Push to GitHub
git init
git add .
git commit -m "Initial commit: Spatial Tools v1.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/spatial-tools.git
git push -u origin main
```

**YOUR GITHUB REPO IS LIVE!**