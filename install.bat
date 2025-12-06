@echo off
echo ============================================================
echo Invoice QC Service - Automated Installation
echo ============================================================
echo.

REM Check if virtual environment exists
if exist venv (
    echo Virtual environment already exists.
    echo.
) else (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        echo Please ensure Python 3.9+ is installed
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install requirements
echo Installing dependencies...
echo This may take a few minutes...
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ============================================================
    echo ERROR: Installation failed!
    echo ============================================================
    echo.
    echo Trying alternative installation method...
    echo.
    
    REM Try installing packages individually
    echo Installing packages individually...
    pip install fastapi
    pip install "uvicorn[standard]"
    pip install pdfplumber
    pip install python-multipart
    pip install python-dotenv
    pip install groq
    
    if errorlevel 1 (
        echo.
        echo ============================================================
        echo Installation still failed!
        echo ============================================================
        echo.
        echo Please see FIX_INSTALLATION.md for troubleshooting steps.
        echo.
        echo Common solutions:
        echo 1. Use Python 3.11 instead of 3.13
        echo 2. Install Visual Studio Build Tools
        echo 3. Use Docker instead: docker-compose up -d
        echo.
        pause
        exit /b 1
    )
)

echo.
echo ============================================================
echo Installation completed successfully!
echo ============================================================
echo.

REM Verify installation
echo Verifying installation...
python verify_setup.py
if errorlevel 1 (
    echo.
    echo WARNING: Some verification checks failed
    echo Please review the output above
    echo.
) else (
    echo.
    echo ============================================================
    echo SUCCESS! All checks passed!
    echo ============================================================
    echo.
)

echo.
echo Next steps:
echo 1. Generate sample data: python generate_sample_invoices.py
echo 2. Test CLI: python -m invoice_qc.cli validate --input sample_invoices.json --report report.json
echo 3. Start API: run_api.bat
echo 4. Start Frontend: run_frontend.bat
echo.
echo For detailed instructions, see SETUP_AND_RUN.md
echo.
pause
