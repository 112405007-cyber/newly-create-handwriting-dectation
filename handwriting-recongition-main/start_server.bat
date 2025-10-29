@echo off
echo Starting Handwriting Verification System...
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import fastapi, uvicorn, torch, torchvision" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install fastapi uvicorn torch torchvision pillow numpy python-multipart starlette requests
)

REM Start the server
echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
