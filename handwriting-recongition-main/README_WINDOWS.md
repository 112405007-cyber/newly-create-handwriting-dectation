# 🖋️ Handwriting Verification - Windows Easy Setup

## 🚀 Super Easy Way to Run (3 Methods)

### Method 1: Double-Click Run (Easiest)
1. **Double-click** `run.bat` file
2. Wait for installation to complete
3. Open browser to `http://localhost:8000`
4. **Done!** 🎉

### Method 2: Python Script
1. **Double-click** `run_simple.py`
2. Wait for installation to complete
3. Open browser to `http://localhost:8000`
4. **Done!** 🎉

### Method 3: VS Code
1. Open folder in VS Code
2. Press `F5` or go to Run → Start Debugging
3. Choose "Run Handwriting Verification Server"
4. Open browser to `http://localhost:8000`
5. **Done!** 🎉

## 📋 What You Need
- **Windows 10/11**
- **Python 3.9+** (Download from https://python.org)
- **Internet connection** (for first-time setup)

## 🎯 How to Use
1. **Upload Images**: Click "Choose File" or drag & drop two handwriting images
2. **Click Verify**: Press the "Verify Handwriting" button
3. **See Results**: Get instant analysis with similarity score

## 🔧 Features
- ✅ **No PyTorch** - Uses simple image processing
- ✅ **Fast Setup** - Installs dependencies automatically
- ✅ **Works Offline** - After first setup
- ✅ **Simple UI** - Easy to use interface
- ✅ **Windows Optimized** - Made for Windows users

## 🛠️ Technical Details
- **Backend**: FastAPI (Python web framework)
- **Image Processing**: PIL/Pillow + NumPy
- **Algorithm**: Feature-based comparison (brightness, edges, texture)
- **Port**: 8000 (http://localhost:8000)

## 🚨 Troubleshooting

### "Python not found"
- Install Python from https://python.org
- Make sure to check "Add Python to PATH" during installation

### "Permission denied"
- Run Command Prompt as Administrator
- Or right-click `run.bat` → "Run as administrator"

### "Port 8000 already in use"
- Close other applications using port 8000
- Or restart your computer

### "Module not found"
- Delete `.venv` folder and run `run.bat` again
- This will reinstall all dependencies

## 📁 Files Created
- `run.bat` - Windows batch file (easiest)
- `run_simple.py` - Python script
- `.vscode/launch.json` - VS Code configuration
- `requirements_simple.txt` - Lightweight dependencies

## 🎉 Success!
If you see "Server will be available at: http://localhost:8000", you're ready to go!

Open your browser and go to **http://localhost:8000** to start using the handwriting verification system.
