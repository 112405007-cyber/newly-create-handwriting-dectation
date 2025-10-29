#!/usr/bin/env python3
"""
Simple Handwriting Verification System
Easy to run on Windows without complex dependencies
"""

import sys
import os
import subprocess

def check_python():
    """Check if Python is available"""
    try:
        import sys
        print(f"✓ Python {sys.version.split()[0]} found")
        return True
    except:
        print("✗ Python not found. Please install Python from https://python.org")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            "fastapi", "uvicorn[standard]", "Pillow", "numpy", 
            "python-multipart", "starlette", "requests"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False

def start_server():
    """Start the FastAPI server"""
    print("\n" + "="*50)
    print("  Starting Handwriting Verification Server")
    print("="*50)
    print("Server will be available at: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    print("="*50)
    
    try:
        import uvicorn
        from app.main import app
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
    except ImportError:
        print("✗ FastAPI not installed. Installing dependencies...")
        if install_dependencies():
            start_server()
    except KeyboardInterrupt:
        print("\n✓ Server stopped by user")
    except Exception as e:
        print(f"✗ Error starting server: {e}")

def main():
    """Main function"""
    print("🖋️  Handwriting Verification System")
    print("=" * 40)
    
    if not check_python():
        input("Press Enter to exit...")
        return
    
    # Try to start server directly
    try:
        start_server()
    except Exception as e:
        print(f"Error: {e}")
        print("Trying to install dependencies first...")
        if install_dependencies():
            start_server()
        else:
            print("Failed to start server. Please check your Python installation.")
            input("Press Enter to exit...")

if __name__ == "__main__":
    main()
