@echo off
echo ============================================================
echo Pushing Invoice QC Service to GitHub
echo ============================================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

REM Check if .git directory exists
if not exist .git (
    echo Initializing git repository...
    git init
    if errorlevel 1 (
        echo ERROR: Failed to initialize git
        pause
        exit /b 1
    )
)

REM Configure git (optional - update with your details)
echo Configuring git...
git config user.name "Parimal"
git config user.email "parimal@example.com"

REM Add all files
echo.
echo Adding all files to git...
git add .
if errorlevel 1 (
    echo ERROR: Failed to add files
    pause
    exit /b 1
)

REM Commit
echo.
echo Committing changes...
git commit -m "Initial commit: Invoice QC Service - AI-powered invoice extraction and validation system"
if errorlevel 1 (
    echo ERROR: Failed to commit
    echo (This might be normal if nothing changed)
)

REM Add remote
echo.
echo Adding remote repository...
git remote remove origin >nul 2>&1
git remote add origin https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git
if errorlevel 1 (
    echo ERROR: Failed to add remote
    pause
    exit /b 1
)

REM Push to GitHub
echo.
echo Pushing to GitHub...
echo (You may be prompted to enter your GitHub credentials)
echo.
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ============================================================
    echo ERROR: Push failed!
    echo ============================================================
    echo.
    echo Possible reasons:
    echo 1. GitHub credentials not configured
    echo 2. Repository doesn't exist
    echo 3. No internet connection
    echo.
    echo Try these steps:
    echo 1. Visit: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System
    echo 2. Verify the repository exists
    echo 3. Check your GitHub credentials
    echo 4. Try again
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo SUCCESS! Code pushed to GitHub!
echo ============================================================
echo.
echo Repository: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System
echo.
echo Next steps:
echo 1. Visit the repository to verify
echo 2. Add collaborators if needed
echo 3. Update README with video link
echo 4. Share the link for submission
echo.
pause
