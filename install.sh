#!/bin/bash

echo "============================================================"
echo "Invoice QC Service - Automated Installation"
echo "============================================================"
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "Virtual environment already exists."
    echo ""
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        echo "Please ensure Python 3.9+ is installed"
        exit 1
    fi
    echo "Virtual environment created successfully!"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo ""

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip
echo ""

# Install requirements
echo "Installing dependencies..."
echo "This may take a few minutes..."
echo ""
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo ""
    echo "============================================================"
    echo "ERROR: Installation failed!"
    echo "============================================================"
    echo ""
    echo "Trying alternative installation method..."
    echo ""
    
    # Try installing packages individually
    echo "Installing packages individually..."
    pip install fastapi
    pip install "uvicorn[standard]"
    pip install pdfplumber
    pip install python-multipart
    pip install python-dotenv
    pip install groq
    
    if [ $? -ne 0 ]; then
        echo ""
        echo "============================================================"
        echo "Installation still failed!"
        echo "============================================================"
        echo ""
        echo "Please see FIX_INSTALLATION.md for troubleshooting steps."
        echo ""
        echo "Common solutions:"
        echo "1. Use Python 3.11 instead of 3.13"
        echo "2. Install build tools: sudo apt-get install build-essential"
        echo "3. Use Docker instead: docker-compose up -d"
        echo ""
        exit 1
    fi
fi

echo ""
echo "============================================================"
echo "Installation completed successfully!"
echo "============================================================"
echo ""

# Verify installation
echo "Verifying installation..."
python verify_setup.py
if [ $? -ne 0 ]; then
    echo ""
    echo "WARNING: Some verification checks failed"
    echo "Please review the output above"
    echo ""
else
    echo ""
    echo "============================================================"
    echo "SUCCESS! All checks passed!"
    echo "============================================================"
    echo ""
fi

echo ""
echo "Next steps:"
echo "1. Generate sample data: python generate_sample_invoices.py"
echo "2. Test CLI: python -m invoice_qc.cli validate --input sample_invoices.json --report report.json"
echo "3. Start API: uvicorn invoice_qc.api:app --reload"
echo "4. Start Frontend: python -m http.server 8080 --directory frontend"
echo ""
echo "For detailed instructions, see SETUP_AND_RUN.md"
echo ""
