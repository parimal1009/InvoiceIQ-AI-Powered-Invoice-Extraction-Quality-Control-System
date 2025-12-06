# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (2 minutes)

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### Step 2: Prepare Sample Data (1 minute)

```bash
# Create pdfs directory
mkdir pdfs

# Download sample invoices from SharePoint link provided
# Or run the example script to generate sample data
python test_example.py
```

### Step 3: Try the CLI (1 minute)

```bash
# Full pipeline: extract + validate
python -m invoice_qc.cli full-run --pdf-dir pdfs --report validation_report.json

# Or extract only
python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted.json

# Or validate only
python -m invoice_qc.cli validate --input extracted.json --report report.json
```

### Step 4: Start the API (30 seconds)

```bash
# Start the API server
uvicorn invoice_qc.api:app --reload --port 8000

# Or use the batch file (Windows)
run_api.bat
```

Visit: http://localhost:8000/docs for interactive API documentation

### Step 5: Use the Web UI (30 seconds)

```bash
# In a new terminal, start frontend server
python -m http.server 8080 --directory frontend

# Or use the batch file (Windows)
run_frontend.bat
```

Visit: http://localhost:8080

## 📋 Quick Test

### Test with Sample Data

```bash
# Run the example script
python test_example.py
```

This will:
1. Create sample invoice data
2. Validate the invoices
3. Generate reports
4. Show you example output

### Test the API

```bash
# Health check
curl http://localhost:8000/health

# Validate JSON (Windows PowerShell)
$json = Get-Content extracted_invoices.json -Raw
Invoke-RestMethod -Uri http://localhost:8000/validate-json -Method POST -Body $json -ContentType "application/json"
```

## 🎯 Common Commands

### CLI Commands

```bash
# Help
python -m invoice_qc.cli --help

# Extract with custom output
python -m invoice_qc.cli extract --pdf-dir ./invoices --output my_data.json

# Validate with custom report
python -m invoice_qc.cli validate --input my_data.json --report my_report.json

# Full pipeline
python -m invoice_qc.cli full-run --pdf-dir ./invoices --report final_report.json
```

### API Endpoints

- **GET** `/health` - Health check
- **POST** `/validate-json` - Validate invoice JSON
- **POST** `/extract-and-validate-pdfs` - Upload and process PDFs
- **GET** `/docs` - Interactive API documentation

### Docker (Optional)

```bash
# Build and run with Docker Compose
docker-compose up -d

# API available at: http://localhost:8000
# Frontend at: http://localhost:8080
```

## 🔧 Troubleshooting

### Issue: "GROQ_API_KEY not found"
**Solution**: Make sure `.env` file exists with the API key

### Issue: "No module named 'invoice_qc'"
**Solution**: Make sure you're in the project root directory

### Issue: "Cannot connect to API"
**Solution**: Ensure the API server is running on port 8000

### Issue: "No PDF files found"
**Solution**: Create `pdfs/` directory and add invoice PDFs

## 📚 Next Steps

1. **Read the full README.md** for detailed documentation
2. **Check ai-notes/** for AI usage insights
3. **Explore the code** in `invoice_qc/` directory
4. **Customize validation rules** in `validator.py`
5. **Add your own invoice formats** to the extractor

## 💡 Tips

- Use the web UI for quick testing and visualization
- Use the CLI for batch processing and automation
- Use the API for integration with other systems
- Check validation_report.json for detailed error analysis
- Modify validation rules in `invoice_qc/validator.py` to fit your needs

## 🎥 Video Tutorial

See the video demonstration in the README for a complete walkthrough.

---

**Need Help?** Check the main README.md or open an issue on GitHub.
