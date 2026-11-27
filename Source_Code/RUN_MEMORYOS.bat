@echo off
echo ==========================================
echo           MemoryOS Presentation
echo ==========================================
echo.
echo Website: http://127.0.0.1:8000/
echo Swagger: http://127.0.0.1:8000/docs
echo.
uvicorn main:app --reload
pause
