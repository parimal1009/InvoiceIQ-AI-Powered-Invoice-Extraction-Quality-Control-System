#!/bin/bash

echo "============================================================"
echo "Pushing Invoice QC Service to GitHub"
echo "============================================================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed"
    echo "Please install Git from: https://git-scm.com/download/linux"
    exit 1
fi

# Check if .git directory exists
if [ ! -d .git ]; then
    echo "Initializing git repository..."
    git init
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to initialize git"
        exit 1
    fi
fi

# Configure git
echo "Configuring git..."
git config user.name "Parimal"
git config user.email "parimal@example.com"

# Add all files
echo ""
echo "Adding all files to git..."
git add .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to add files"
    exit 1
fi

# Commit
echo ""
echo "Committing changes..."
git commit -m "Initial commit: Invoice QC Service - AI-powered invoice extraction and validation system"
if [ $? -ne 0 ]; then
    echo "(This might be normal if nothing changed)"
fi

# Add remote
echo ""
echo "Adding remote repository..."
git remote remove origin 2>/dev/null
git remote add origin https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to add remote"
    exit 1
fi

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
echo "(You may be prompted to enter your GitHub credentials)"
echo ""
git branch -M main
git push -u origin main

if [ $? -ne 0 ]; then
    echo ""
    echo "============================================================"
    echo "ERROR: Push failed!"
    echo "============================================================"
    echo ""
    echo "Possible reasons:"
    echo "1. GitHub credentials not configured"
    echo "2. Repository doesn't exist"
    echo "3. No internet connection"
    echo ""
    echo "Try these steps:"
    echo "1. Visit: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System"
    echo "2. Verify the repository exists"
    echo "3. Check your GitHub credentials"
    echo "4. Try again"
    echo ""
    exit 1
fi

echo ""
echo "============================================================"
echo "SUCCESS! Code pushed to GitHub!"
echo "============================================================"
echo ""
echo "Repository: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System"
echo ""
echo "Next steps:"
echo "1. Visit the repository to verify"
echo "2. Add collaborators if needed"
echo "3. Update README with video link"
echo "4. Share the link for submission"
echo ""
