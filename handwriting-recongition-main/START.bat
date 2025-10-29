@echo off
title Handwriting Verification System
color 0A
echo.
echo  ==========================================
echo   🖋️  HANDWRITING VERIFICATION SYSTEM
echo  ==========================================
echo.
echo  Starting server...
echo  Please wait while dependencies are installed...
echo.

REM Install dependencies
pip install fastapi uvicorn pillow numpy python-multipart starlette requests >nul 2>&1

echo  ✓ Dependencies ready!
echo.
echo  🌐 Server starting at: http://localhost:8000
echo  📱 Open this URL in your browser
echo.
echo  Press Ctrl+C to stop the server
echo  ==========================================
echo.

REM Start server
python -c "from app.main import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8000)"

pause
