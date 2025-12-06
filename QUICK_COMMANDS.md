# ⚡ Quick Commands Reference

## 🚀 Fast Setup (Copy & Paste)

### Windows Setup
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python verify_setup.py
```

### Linux/Mac Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python verify_setup.py
```

---

## 🎯 Run Everything (3 Terminals)

### Terminal 1: Generate Data & Test
```bash
# Activate environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Generate sample data
python generate_sample_invoices.py

# Test CLI
python -m invoice_qc.cli validate --input sample_invoices.json --report report.json
```

### Terminal 2: Start API
```bash
# Activate environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Start API server
uvicorn invoice_qc.api:app --reload --port 8000
```

### Terminal 3: Start Frontend
```bash
# Activate environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Start frontend server
python -m http.server 8080 --directory frontend
```

---

## 🌐 Access URLs

| Service | URL | Description |
|---------|-----|-------------|
| **API Docs** | http://localhost:8000/docs | Interactive API documentation |
| **API Health** | http://localhost:8000/health | Health check endpoint |
| **Web UI** | http://localhost:8080 | Invoice QC Console |
| **ReDoc** | http://localhost:8000/redoc | Alternative API docs |

---

## 📋 Common CLI Commands

```bash
# Extract from PDFs
python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted.json

# Validate JSON
python -m invoice_qc.cli validate --input sample_invoices.json --report report.json

# Full pipeline
python -m invoice_qc.cli full-run --pdf-dir pdfs --report report.json

# Get help
python -m invoice_qc.cli --help
```

---

## 🧪 Test Commands

```bash
# Verify setup
python verify_setup.py

# Run tests
python run_tests.py

# Run example
python test_example.py

# Generate sample data
python generate_sample_invoices.py
```

---

## 🐳 Docker Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild
docker-compose up -d --build
```

---

## 🔧 Troubleshooting Quick Fixes

### Fix: Module not found
```bash
pip install -r requirements.txt
```

### Fix: Port in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Fix: PowerShell execution policy
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Fix: API key not found
Check `.env` file exists with (see `.env.example` for template):
```
GROQ_API_KEY="your_groq_api_key_here"
HF_TOKEN="your_hugging_face_token_here"
```

---

## 📊 View Results

```bash
# View JSON report (Windows)
type report.json | more

# View JSON report (Linux/Mac)
cat report.json | jq '.summary'

# View with Python
python -m json.tool report.json
```

---

## 🎬 One-Line Demo

```bash
python generate_sample_invoices.py && python -m invoice_qc.cli validate --input sample_invoices.json --report report.json && type report.json
```

---

## 💡 Pro Tips

1. **Keep API running** in one terminal while testing
2. **Use Swagger UI** (http://localhost:8000/docs) for API testing
3. **Check logs** in terminal for debugging
4. **Use virtual environment** always (see `(venv)` in prompt)
5. **Generate sample data** first if no PDFs available

---

## 📱 Quick Status Check

```bash
# Check if API is running
curl http://localhost:8000/health

# Check if frontend is accessible
curl http://localhost:8080

# Check Python packages
pip list | grep -E "fastapi|uvicorn|pdfplumber|groq"
```

---

## 🎯 Complete Workflow (Copy All)

```bash
# 1. Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 2. Generate data
python generate_sample_invoices.py

# 3. Test CLI
python -m invoice_qc.cli validate --input sample_invoices.json --report report.json

# 4. Start API (in new terminal)
uvicorn invoice_qc.api:app --reload

# 5. Start Frontend (in new terminal)
python -m http.server 8080 --directory frontend

# 6. Open browser
# http://localhost:8000/docs
# http://localhost:8080
```

---

**For detailed instructions, see SETUP_AND_RUN.md**
