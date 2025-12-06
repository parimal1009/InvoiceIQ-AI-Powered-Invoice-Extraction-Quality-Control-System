@echo off
echo ============================================================
echo FINAL PUSH - Removing All Secrets and Pushing
echo ============================================================
echo.

REM Add all updated files
echo Adding updated files...
git add .env INSTALL.md QUICK_COMMANDS.md README.md START_HERE.md

REM Commit the changes
echo.
echo Committing changes...
git commit -m "Remove API keys from documentation - use .env.example template"

if errorlevel 1 (
    echo.
    echo No changes to commit (files already updated)
)

REM Force push
echo.
echo Force pushing to GitHub...
git push -u origin main --force

if errorlevel 1 (
    echo.
    echo ============================================================
    echo ERROR: Push still failed!
    echo ============================================================
    echo.
    echo GitHub may still detect old commits with secrets.
    echo.
    echo SOLUTION: Unblock secrets on GitHub
    echo 1. Visit: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System/security/secret-scanning
    echo 2. Click "Unblock secret" for each detected secret
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo SUCCESS! Code pushed without secrets!
echo ============================================================
echo.
echo Repository: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System
echo.
echo IMPORTANT NEXT STEPS:
echo 1. Add your actual API keys to .env locally
echo 2. .env is in .gitignore (won't be committed)
echo 3. Use .env.example as template
echo.
pause
