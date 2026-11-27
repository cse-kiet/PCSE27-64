@echo off
echo Starting AI Memory Reconstruction API...
echo.
echo Open http://127.0.0.1:8000/docs in your browser.
echo.
uvicorn main:app --reload
pause
