# Complete Setup and Run Guide

## 🚀 Step-by-Step Installation and Execution Guide

This guide will walk you through setting up and running the Invoice QC Service from scratch.

---

## 📋 Prerequisites

Before starting, ensure you have:
- **Python 3.9 or higher** installed
- **pip** package manager
- **Internet connection** (for AI API access)
- **Command prompt or terminal** access

### Check Python Version
```bash
python --version
# Should show Python 3.9.x or higher
```

If Python is not installed, download from: https://www.python.org/downloads/

---

## 🔧 Step 1: Setup Project

### Option A: If you have the project files
```bash
# Navigate to project directory
cd path\to\invoice-qc-service
```

### Option B: If cloning from GitHub
```bash
# Clone the repository
git clone <repository-url>
cd invoice-qc-service
```

---

## 📦 Step 2: Create Virtual Environment

### Windows (Command Prompt)
```cmd
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# You should see (venv) in your prompt
```

### Windows (PowerShell)
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\Activate.ps1

# If you get execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Linux/Mac
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# You should see (venv) in your prompt
```

---

## 📥 Step 3: Install Dependencies

### Option A: Automated Installation (Recommended)

**Windows:**
```cmd
install.bat
```

**Linux/Mac:**
```bash
chmod +x install.sh
./install.sh
```

This script will:
- Create virtual environment
- Upgrade pip
- Install all dependencies
- Verify installation
- Show next steps

### Option B: Manual Installation

With virtual environment activated:

```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed fastapi-X.X.X uvicorn-X.X.X pdfplumber-X.X.X ...
```

### Verify Installation
```bash
pip list
```

You should see:
- fastapi
- uvicorn
- pdfplumber
- python-multipart
- python-dotenv
- groq
- pydantic

### ⚠️ Installation Issues?

If you encounter errors (especially with Python 3.13), see **FIX_INSTALLATION.md** for solutions:
- Use Python 3.11 (recommended)
- Install packages individually
- Use Docker alternative

---

## ✅ Step 4: Verify Setup

Run the verification script:

```bash
python verify_setup.py
```

**Expected output:**
```
============================================================
INVOICE QC SERVICE - SETUP VERIFICATION
============================================================

[1] Checking Python Version...
  ✓ Python 3.11.x

[2] Checking Project Structure...
  ✓ invoice_qc/ package
  ✓ frontend/ directory
  ✓ ai-notes/ directory

[3] Checking Core Files...
  ✓ __init__.py
  ✓ extractor.py
  ✓ validator.py
  ✓ cli.py
  ✓ api.py

...

✓ ALL CHECKS PASSED - Setup is complete!
```

---

## 📂 Step 5: Prepare Sample Data

### Option A: Generate Sample JSON Data
```bash
python generate_sample_invoices.py
```

**Output:**
```
Generating sample invoices...
✓ Generated 20 sample invoices
✓ Saved to: sample_invoices.json
```

### Option B: Download Real PDFs
1. Download sample invoices from the provided SharePoint link
2. Create `pdfs` directory:
   ```bash
   mkdir pdfs
   ```
3. Place PDF files in the `pdfs/` directory

---

## 🎯 Step 6: Test the Application

### Test 1: Run Example Script
```bash
python test_example.py
```

**Expected output:**
```
======================================================================
Invoice QC Service - Example Usage
======================================================================

[Example 1] Extracting invoices from PDFs...
----------------------------------------------------------------------
✓ Created sample invoice data

[Example 2] Validating invoices...
----------------------------------------------------------------------

Validation Summary:
  Total Invoices:   2
  Valid:            1 ✓
  Invalid:          1 ✗
  Success Rate:     50.0%
```

### Test 2: Run Test Suite
```bash
python run_tests.py
```

**Expected output:**
```
======================================================================
INVOICE QC SERVICE - TEST SUITE
======================================================================

[Test] Valid Invoice
  ✓ PASS - Valid: True

[Test] Missing Invoice Number
  ✓ PASS - Valid: False
  Errors: ['missing_field: invoice_number']

...

Test Results: 7 passed, 0 failed
✓ ALL TESTS PASSED
```

---

## 🖥️ Step 7: Run the CLI

### Command 1: Validate JSON Data
```bash
python -m invoice_qc.cli validate --input sample_invoices.json --report validation_report.json
```

**Expected output:**
```
Validating invoices from: sample_invoices.json
Loaded 20 invoices

============================================================
INVOICE VALIDATION SUMMARY
============================================================
Total Invoices:   20
Valid Invoices:   14 ✓
Invalid Invoices: 6 ✗
Validation Rate:  70.0%

Top Error Types:
  • missing_field: buyer_name: 3
  • business_rule_failed: tax_calculation_mismatch: 2
  • business_rule_failed: due_date_before_invoice_date: 1
============================================================

✓ Validation report saved to validation_report.json
```

### Command 2: Extract from PDFs (if you have PDFs)
```bash
python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted_invoices.json
```

### Command 3: Full Pipeline
```bash
python -m invoice_qc.cli full-run --pdf-dir pdfs --report full_report.json
```

---

## 🌐 Step 8: Run the API Server

### Start the API
```bash
uvicorn invoice_qc.api:app --reload --port 8000
```

**Or use the batch file (Windows):**
```cmd
run_api.bat
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Test the API

**Open a NEW terminal** (keep the API running) and test:

#### Test 1: Health Check
```bash
# Windows (PowerShell)
Invoke-RestMethod -Uri "http://localhost:8000/health"

# Linux/Mac
curl http://localhost:8000/health
```

**Expected response:**
```json
{
  "status": "ok",
  "service": "Invoice QC Service",
  "version": "1.0.0"
}
```

#### Test 2: Validate JSON
```bash
# Windows (PowerShell)
$json = Get-Content sample_invoices.json -Raw
Invoke-RestMethod -Uri "http://localhost:8000/validate-json" -Method POST -Body $json -ContentType "application/json"

# Linux/Mac
curl -X POST http://localhost:8000/validate-json \
  -H "Content-Type: application/json" \
  -d @sample_invoices.json
```

#### Test 3: Open API Documentation
Open your browser and visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

You can test all endpoints interactively from the Swagger UI!

---

## 🎨 Step 9: Run the Web UI

### Start the Frontend Server

**Open a NEW terminal** (keep the API running) and run:

```bash
# Activate virtual environment first
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Start frontend server
python -m http.server 8080 --directory frontend
```

**Or use the batch file (Windows):**
```cmd
run_frontend.bat
```

**Expected output:**
```
Serving HTTP on :: port 8080 (http://[::]:8080/) ...
```

### Access the Web UI

Open your browser and visit:
**http://localhost:8080**

### Using the Web UI

#### Option 1: Validate JSON
1. Click the **"Paste JSON"** tab
2. Paste your invoice JSON data (or use sample_invoices.json content)
3. Click **"Validate JSON"** button
4. View the results with color-coded status

#### Option 2: Upload PDFs
1. Click the **"Upload PDFs"** tab
2. Drag and drop PDF files or click **"Choose Files"**
3. Click **"Process PDFs"** button
4. View extraction and validation results

#### Features to Try:
- **Filter results**: Click "Valid Only" or "Invalid Only"
- **View errors**: Each invalid invoice shows detailed error messages
- **Summary stats**: See total, valid, invalid counts and success rate

---

## 📊 Step 10: View Results

### CLI Results
```bash
# View validation report
type validation_report.json  # Windows
cat validation_report.json   # Linux/Mac

# Or use a JSON viewer
python -m json.tool validation_report.json
```

### API Results
Results are returned as JSON responses and can be viewed in:
- Terminal output
- Swagger UI
- Browser developer tools (Network tab)

### Web UI Results
Results are displayed directly in the browser with:
- Summary statistics
- Color-coded status badges
- Detailed error messages
- Filtering options

---

## 🎬 Complete Workflow Example

Here's a complete end-to-end workflow:

```bash
# 1. Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 2. Generate sample data
python generate_sample_invoices.py

# 3. Validate using CLI
python -m invoice_qc.cli validate --input sample_invoices.json --report report.json

# 4. View results
type report.json | more  # Windows
cat report.json | jq '.summary'  # Linux/Mac (if jq installed)

# 5. Start API (Terminal 1)
uvicorn invoice_qc.api:app --reload

# 6. Start Frontend (Terminal 2)
python -m http.server 8080 --directory frontend

# 7. Open browser
# - API Docs: http://localhost:8000/docs
# - Web UI: http://localhost:8080

# 8. Test in Web UI
# - Upload PDFs or paste JSON
# - View validation results
```

---

## 🐳 Alternative: Run with Docker

If you prefer Docker:

### Build and Run
```bash
# Build and start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Access Services
- **API**: http://localhost:8000
- **Frontend**: http://localhost:8080

---

## 🔍 Troubleshooting

### Issue 1: "Python not found"
**Solution:**
- Install Python from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation
- Restart your terminal

### Issue 2: "pip not found"
**Solution:**
```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

### Issue 3: "Module not found" errors
**Solution:**
```bash
# Make sure virtual environment is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 4: "GROQ_API_KEY not found"
**Solution:**
- Verify `.env` file exists in project root
- Check it contains your actual API keys:
  ```
  GROQ_API_KEY="your_actual_groq_key_here"
  HF_TOKEN="your_actual_hugging_face_token_here"
  ```

### Issue 5: "Port already in use"
**Solution:**
```bash
# Windows - Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Linux/Mac - Find and kill process
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn invoice_qc.api:app --reload --port 8001
```

### Issue 6: "Cannot connect to API from frontend"
**Solution:**
- Ensure API is running on port 8000
- Check browser console for CORS errors
- Verify API health: http://localhost:8000/health

### Issue 7: "PDF extraction fails"
**Solution:**
- Check internet connection (AI API requires internet)
- Verify GROQ_API_KEY in .env file
- Check API rate limits (30 requests/minute on free tier)

### Issue 8: PowerShell execution policy error
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📝 Quick Reference Commands

### Virtual Environment
```bash
# Activate
venv\Scripts\activate  # Windows CMD
venv\Scripts\Activate.ps1  # Windows PowerShell
source venv/bin/activate  # Linux/Mac

# Deactivate
deactivate
```

### CLI Commands
```bash
# Extract
python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted.json

# Validate
python -m invoice_qc.cli validate --input extracted.json --report report.json

# Full run
python -m invoice_qc.cli full-run --pdf-dir pdfs --report report.json

# Help
python -m invoice_qc.cli --help
```

### API Commands
```bash
# Start API
uvicorn invoice_qc.api:app --reload --port 8000

# Start with custom host
uvicorn invoice_qc.api:app --host 0.0.0.0 --port 8000

# Start without reload (production)
uvicorn invoice_qc.api:app --port 8000
```

### Frontend Commands
```bash
# Start frontend
python -m http.server 8080 --directory frontend

# Start on different port
python -m http.server 8081 --directory frontend
```

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Virtual environment is activated (see `(venv)` in prompt)
- [ ] All packages installed (`pip list` shows required packages)
- [ ] Setup verification passes (`python verify_setup.py`)
- [ ] Tests pass (`python run_tests.py`)
- [ ] CLI works (`python -m invoice_qc.cli --help`)
- [ ] API starts (`uvicorn invoice_qc.api:app --reload`)
- [ ] API health check works (http://localhost:8000/health)
- [ ] Frontend loads (http://localhost:8080)
- [ ] Can validate sample data

---

## 🎯 Next Steps

Once everything is running:

1. **Explore the CLI**
   - Try all three commands
   - Experiment with different data

2. **Test the API**
   - Use Swagger UI at http://localhost:8000/docs
   - Try all endpoints
   - Upload test PDFs

3. **Use the Web UI**
   - Upload PDFs
   - Paste JSON data
   - Try filtering results

4. **Read the Documentation**
   - README.md for complete details
   - API_EXAMPLES.md for integration
   - DEMO_GUIDE.md for video recording

5. **Prepare for Submission**
   - Review SUBMISSION_CHECKLIST.md
   - Record video demonstration
   - Create GitHub repository

---

## 📞 Getting Help

If you encounter issues:

1. **Check this guide** for troubleshooting section
2. **Run verification**: `python verify_setup.py`
3. **Check logs**: Look at terminal output for error messages
4. **Review documentation**: See README.md and other guides
5. **Test components individually**: CLI → API → Frontend

---

## 🎉 Success!

If you've completed all steps, you should now have:
- ✅ Working CLI interface
- ✅ Running API server
- ✅ Functional web UI
- ✅ Sample data to test with
- ✅ All components verified

**You're ready to use the Invoice QC Service!**

---

**For detailed usage instructions, see:**
- **QUICKSTART.md** - Quick tutorial
- **README.md** - Complete documentation
- **API_EXAMPLES.md** - API integration examples
- **DEMO_GUIDE.md** - Video demonstration guide

**Happy invoice processing!** 🚀
