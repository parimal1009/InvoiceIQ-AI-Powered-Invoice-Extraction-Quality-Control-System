# 📊 Visual Setup & Run Guide

## 🎯 Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     INVOICE QC SERVICE                          │
│                    Complete Setup Flow                          │
└─────────────────────────────────────────────────────────────────┘

STEP 1: SETUP ENVIRONMENT
┌─────────────────────────────────────────────────────────────────┐
│  $ python -m venv venv                                          │
│  $ venv\Scripts\activate                    [Windows]           │
│  $ source venv/bin/activate                 [Linux/Mac]         │
│                                                                 │
│  Result: (venv) appears in your prompt ✓                       │
└─────────────────────────────────────────────────────────────────┘
                              ↓
STEP 2: INSTALL DEPENDENCIES
┌─────────────────────────────────────────────────────────────────┐
│  $ pip install -r requirements.txt                              │
│                                                                 │
│  Installing:                                                    │
│    ✓ fastapi      (REST API)                                   │
│    ✓ uvicorn      (Server)                                     │
│    ✓ pdfplumber   (PDF processing)                             │
│    ✓ groq         (AI API)                                     │
│    ✓ pydantic     (Validation)                                 │
└─────────────────────────────────────────────────────────────────┘
                              ↓
STEP 3: VERIFY SETUP
┌─────────────────────────────────────────────────────────────────┐
│  $ python verify_setup.py                                       │
│                                                                 │
│  Checking:                                                      │
│    ✓ Python version                                            │
│    ✓ Project structure                                         │
│    ✓ Dependencies                                              │
│    ✓ Configuration                                             │
│                                                                 │
│  Result: ALL CHECKS PASSED ✓                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
STEP 4: PREPARE DATA
┌─────────────────────────────────────────────────────────────────┐
│  $ python generate_sample_invoices.py                           │
│                                                                 │
│  Creates: sample_invoices.json (20 test invoices)              │
│                                                                 │
│  OR                                                             │
│                                                                 │
│  $ mkdir pdfs                                                   │
│  $ [Place PDF files in pdfs/ directory]                        │
└─────────────────────────────────────────────────────────────────┘
                              ↓
                    ┌─────────┴─────────┐
                    │                   │
              ┌─────▼─────┐      ┌─────▼─────┐      ┌─────▼─────┐
              │    CLI    │      │    API    │      │  WEB UI   │
              └───────────┘      └───────────┘      └───────────┘
```

---

## 🖥️ Three Ways to Use the System

### Option 1: CLI (Command Line)
```
┌──────────────────────────────────────────────────────────────┐
│  TERMINAL                                                    │
├──────────────────────────────────────────────────────────────┤
│  $ python -m invoice_qc.cli validate \                      │
│      --input sample_invoices.json \                         │
│      --report report.json                                   │
│                                                              │
│  Output:                                                     │
│  ════════════════════════════════════════                   │
│  INVOICE VALIDATION SUMMARY                                 │
│  ════════════════════════════════════════                   │
│  Total Invoices:   20                                       │
│  Valid Invoices:   14 ✓                                     │
│  Invalid Invoices: 6 ✗                                      │
│  Validation Rate:  70.0%                                    │
│  ════════════════════════════════════════                   │
│                                                              │
│  ✓ Saved to report.json                                     │
└──────────────────────────────────────────────────────────────┘
```

### Option 2: REST API
```
┌──────────────────────────────────────────────────────────────┐
│  TERMINAL 1: Start API                                      │
├──────────────────────────────────────────────────────────────┤
│  $ uvicorn invoice_qc.api:app --reload                      │
│                                                              │
│  INFO: Uvicorn running on http://127.0.0.1:8000             │
│  INFO: Application startup complete.                        │
└──────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────┐
│  BROWSER: Open API Docs                                     │
├──────────────────────────────────────────────────────────────┤
│  URL: http://localhost:8000/docs                            │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Invoice QC Service API                            │    │
│  │  ─────────────────────────────────────────────     │    │
│  │                                                     │    │
│  │  GET  /health              Health check            │    │
│  │  POST /validate-json       Validate invoices       │    │
│  │  POST /extract-and-validate-pdfs  Process PDFs     │    │
│  │                                                     │    │
│  │  [Try it out] buttons for interactive testing      │    │
│  └────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────┘
```

### Option 3: Web UI
```
┌──────────────────────────────────────────────────────────────┐
│  TERMINAL 2: Start Frontend                                 │
├──────────────────────────────────────────────────────────────┤
│  $ python -m http.server 8080 --directory frontend          │
│                                                              │
│  Serving HTTP on :: port 8080                               │
└──────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────┐
│  BROWSER: Invoice QC Console                                │
├──────────────────────────────────────────────────────────────┤
│  URL: http://localhost:8080                                 │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  📄 Invoice QC Console                             │    │
│  │  ═══════════════════════════════════════════       │    │
│  │                                                     │    │
│  │  [Upload PDFs] [Paste JSON]                        │    │
│  │                                                     │    │
│  │  ┌─────────────────────────────────────────┐       │    │
│  │  │  Drag & drop PDFs here                  │       │    │
│  │  │  or click to browse                     │       │    │
│  │  └─────────────────────────────────────────┘       │    │
│  │                                                     │    │
│  │  [🚀 Process PDFs]                                 │    │
│  │                                                     │    │
│  │  ─────────────────────────────────────────────     │    │
│  │  📊 Validation Results                             │    │
│  │  ─────────────────────────────────────────────     │    │
│  │                                                     │    │
│  │  Total: 20  Valid: 14 ✓  Invalid: 6 ✗             │    │
│  │                                                     │    │
│  │  [All] [Valid Only] [Invalid Only]                 │    │
│  │                                                     │    │
│  │  Invoice #    Status      Errors                   │    │
│  │  ─────────────────────────────────────────────     │    │
│  │  INV-001      ✓ Valid     No errors                │    │
│  │  INV-002      ✗ Invalid   • missing buyer_name    │    │
│  │                            • tax_mismatch          │    │
│  └────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔄 Complete System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACES                          │
├─────────────┬─────────────────────┬─────────────────────────────┤
│             │                     │                             │
│    CLI      │      REST API       │         WEB UI              │
│  Terminal   │   http://8000       │    http://8080              │
│             │                     │                             │
└──────┬──────┴──────────┬──────────┴──────────┬──────────────────┘
       │                 │                     │
       └─────────────────┼─────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      CORE MODULES                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────┐         ┌──────────────────┐            │
│  │   EXTRACTOR      │         │    VALIDATOR     │            │
│  │                  │         │                  │            │
│  │  • PDF → Text    │────────▶│  • 12 Rules      │            │
│  │  • AI Parsing    │         │  • Error Report  │            │
│  │  • JSON Output   │         │  • Summary Stats │            │
│  └──────────────────┘         └──────────────────┘            │
│           │                            │                        │
│           ▼                            ▼                        │
│  ┌─────────────────────────────────────────────┐              │
│  │         STRUCTURED INVOICE DATA             │              │
│  │  • 15 fields + line items                   │              │
│  │  • Validation results                       │              │
│  │  • Error details                            │              │
│  └─────────────────────────────────────────────┘              │
└─────────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────┐         ┌──────────────────┐            │
│  │   GROQ API       │         │   PDF FILES      │            │
│  │                  │         │                  │            │
│  │  Llama 3.3 70B   │         │  Invoice PDFs    │            │
│  │  Extraction      │         │  from SharePoint │            │
│  └──────────────────┘         └──────────────────┘            │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure Visual

```
invoice-qc-service/
│
├── 📦 invoice_qc/              ← Core Python Package
│   ├── __init__.py
│   ├── extractor.py            ← AI-powered extraction
│   ├── validator.py            ← 12 validation rules
│   ├── cli.py                  ← Command-line interface
│   └── api.py                  ← FastAPI REST API
│
├── 🎨 frontend/                ← Web Interface
│   ├── index.html              ← UI layout
│   └── app.js                  ← Frontend logic
│
├── 📚 Documentation/
│   ├── README.md               ← Main docs (500+ lines)
│   ├── SETUP_AND_RUN.md        ← This guide
│   ├── QUICKSTART.md           ← 5-min tutorial
│   ├── API_EXAMPLES.md         ← Integration examples
│   └── ... (6 more docs)
│
├── 🧪 Testing/
│   ├── test_example.py         ← Usage examples
│   ├── run_tests.py            ← Test suite
│   ├── generate_sample_invoices.py
│   └── verify_setup.py         ← Setup checker
│
├── ⚙️ Configuration/
│   ├── .env                    ← API keys
│   ├── requirements.txt        ← Dependencies
│   ├── Dockerfile              ← Container
│   └── docker-compose.yml      ← Multi-container
│
└── 📂 Data/ (user-created)
    ├── pdfs/                   ← Input PDFs
    ├── sample_invoices.json    ← Generated data
    └── validation_report.json  ← Results
```

---

## 🎬 Step-by-Step Visual Workflow

### Workflow 1: CLI Validation
```
┌─────────┐    ┌─────────┐    ┌──────────┐    ┌─────────┐
│  JSON   │───▶│   CLI   │───▶│Validator │───▶│ Report  │
│  File   │    │ Command │    │ Engine   │    │  JSON   │
└─────────┘    └─────────┘    └──────────┘    └─────────┘
                                     │
                                     ▼
                            ┌─────────────────┐
                            │ Console Output  │
                            │ • Total: 20     │
                            │ • Valid: 14 ✓   │
                            │ • Invalid: 6 ✗  │
                            └─────────────────┘
```

### Workflow 2: API Processing
```
┌─────────┐    ┌─────────┐    ┌──────────┐    ┌──────────┐
│  PDF    │───▶│   API   │───▶│Extractor │───▶│Validator │
│  Upload │    │Endpoint │    │ (AI)     │    │ Engine   │
└─────────┘    └─────────┘    └──────────┘    └──────────┘
                                                     │
                                                     ▼
                                            ┌─────────────┐
                                            │ JSON Result │
                                            │ • Extracted │
                                            │ • Validated │
                                            │ • Errors    │
                                            └─────────────┘
```

### Workflow 3: Web UI Flow
```
┌──────────┐    ┌─────────┐    ┌─────────┐    ┌──────────┐
│  User    │───▶│ Browser │───▶│   API   │───▶│Processing│
│  Upload  │    │Frontend │    │ Backend │    │ Pipeline │
└──────────┘    └─────────┘    └─────────┘    └──────────┘
                     ▲                               │
                     │                               ▼
                     │                        ┌──────────┐
                     └────────────────────────│ Results  │
                              Display         │ Display  │
                                             └──────────┘
```

---

## 🚦 Status Indicators

### System Status
```
✓ Setup Complete       → All dependencies installed
✓ API Running          → http://localhost:8000/health returns OK
✓ Frontend Running     → http://localhost:8080 accessible
✓ Tests Passing        → run_tests.py shows all green
✓ Ready for Use        → All systems operational
```

### Invoice Status
```
✓ Valid Invoice        → Green badge, no errors
✗ Invalid Invoice      → Red badge, error list shown
⚠ Warning              → Yellow badge, minor issues
```

---

## 📊 Data Flow Diagram

```
INPUT                PROCESSING              OUTPUT
─────                ──────────              ──────

PDF Files            ┌──────────┐           JSON Data
  │                  │          │              │
  ├─────────────────▶│Extractor │──────────────┤
  │                  │  (AI)    │              │
  │                  └──────────┘              │
  │                       │                    │
  │                       ▼                    │
  │                  ┌──────────┐              │
  │                  │          │              │
  └─────────────────▶│Validator │──────────────┤
                     │(12 Rules)│              │
                     └──────────┘              │
                          │                    │
                          ▼                    ▼
                     
                     Results              Reports
                     • Valid count        • validation_report.json
                     • Invalid count      • Console output
                     • Error details      • Web UI display
                     • Summary stats      • API response
```

---

## 🎯 Quick Decision Tree

```
Do you have invoice PDFs?
│
├─ YES ──▶ Use CLI extract or API upload
│          python -m invoice_qc.cli extract --pdf-dir pdfs
│
└─ NO ───▶ Generate sample data
           python generate_sample_invoices.py

Do you need automation?
│
├─ YES ──▶ Use CLI in scripts/cron
│          python -m invoice_qc.cli full-run
│
└─ NO ───▶ Use Web UI for manual QC
           http://localhost:8080

Do you need integration?
│
├─ YES ──▶ Use REST API
│          POST http://localhost:8000/validate-json
│
└─ NO ───▶ Use CLI for one-off tasks
           python -m invoice_qc.cli validate
```

---

## 🔍 Troubleshooting Visual Guide

```
Problem: Module not found
    │
    ├─ Check: Virtual environment activated?
    │   └─ See (venv) in prompt?
    │       ├─ NO ──▶ Run: venv\Scripts\activate
    │       └─ YES ─▶ Continue
    │
    └─ Run: pip install -r requirements.txt

Problem: API won't start
    │
    ├─ Check: Port 8000 in use?
    │   └─ Run: netstat -ano | findstr :8000
    │       ├─ YES ──▶ Kill process or use different port
    │       └─ NO ──▶ Continue
    │
    └─ Check: Dependencies installed?
        └─ Run: pip list | grep fastapi

Problem: Frontend can't connect
    │
    ├─ Check: API running?
    │   └─ Visit: http://localhost:8000/health
    │       ├─ NO ──▶ Start API first
    │       └─ YES ─▶ Continue
    │
    └─ Check: CORS enabled?
        └─ See api.py: CORSMiddleware configured
```

---

**For detailed instructions, see SETUP_AND_RUN.md**
**For quick commands, see QUICK_COMMANDS.md**
