@echo off
echo Starting Frontend Server...
echo.
echo Frontend will be available at: http://localhost:8080
echo.
echo Make sure the API is running on http://localhost:8000
echo.

python -m http.server 8080 --directory frontend
