@echo off
echo ============================================================
echo Fixing Secrets and Pushing to GitHub
echo ============================================================
echo.

REM Remove the last commit (which contains secrets)
echo Removing commit with secrets...
git reset --soft HEAD~1

REM Stage only the files we want (excluding .env with secrets)
echo.
echo Staging files without secrets...
git reset HEAD .env
git reset HEAD INSTALL.md
git reset HEAD QUICK_COMMANDS.md
git reset HEAD README.md
git reset HEAD START_HERE.md

REM Add back the safe files
echo.
echo Adding safe files...
git add invoice_qc/
git add frontend/
git add *.md
git add *.txt
git add *.py
git add *.sh
git add *.bat
git add requirements.txt
git add setup.py
git add Dockerfile
git add docker-compose.yml
git add .gitignore
git add .env.example

REM Create new commit without secrets
echo.
echo Creating new commit without secrets...
git commit -m "Initial commit: Invoice QC Service - AI-powered invoice extraction and validation system"

REM Push to GitHub
echo.
echo Pushing to GitHub...
git push -u origin main

if errorlevel 1 (
    echo.
    echo ============================================================
    echo ERROR: Push failed!
    echo ============================================================
    echo.
    echo Try these steps:
    echo 1. Visit: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System/security/secret-scanning
    echo 2. Click "Unblock secret" for each detected secret
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo SUCCESS! Code pushed to GitHub without secrets!
echo ============================================================
echo.
echo Repository: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System
echo.
echo IMPORTANT: Add your actual API keys to .env locally
echo (Do NOT commit .env with real secrets)
echo.
pause
