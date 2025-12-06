# Invoice QC Service

## Overview

A comprehensive Invoice Extraction & Quality Control Service that processes B2B invoice PDFs, extracts structured data using AI (Llama 3.3 70B via Groq), validates against business rules, and provides multiple interfaces (CLI, REST API, and Web UI).

**Completed Components:**
- ✅ PDF Extraction Module (AI-powered with Llama 3.3 70B)
- ✅ Validation Core with comprehensive rules
- ✅ Python CLI Tool
- ✅ FastAPI HTTP API
- ✅ Web-based QC Console (Fullstack Bonus)

## Schema & Validation Design

### Invoice Schema Fields

**Core Invoice-Level Fields (12 fields):**

1. **invoice_number** (string): Unique identifier for the invoice
2. **invoice_date** (string, ISO format): Date when invoice was issued
3. **due_date** (string, ISO format): Payment due date
4. **seller_name** (string): Name of the selling company
5. **seller_address** (string): Seller's business address
6. **seller_tax_id** (string): Seller's VAT/Tax ID
7. **buyer_name** (string): Name of the buying company
8. **buyer_address** (string): Buyer's business address
9. **buyer_tax_id** (string): Buyer's VAT/Tax ID
10. **currency** (string): Currency code (EUR, USD, INR, etc.)
11. **net_total** (float): Total before tax
12. **tax_amount** (float): Total tax amount
13. **gross_total** (float): Final total including tax
14. **payment_terms** (string): Payment terms description
15. **external_reference** (string, optional): PO number or external reference

**Line Items Structure:**
- **description** (string): Item/service description
- **quantity** (float): Quantity ordered
- **unit_price** (float): Price per unit
- **line_total** (float): Total for this line item

### Validation Rules

**Completeness Rules (4 rules):**
1. **invoice_number_required**: Every invoice must have a non-empty invoice_number
   - *Rationale*: Essential for tracking and preventing duplicates
2. **invoice_date_required**: Invoice date must be present
   - *Rationale*: Critical for accounting and payment tracking
3. **parties_required**: Both seller_name and buyer_name must be non-empty
   - *Rationale*: Legal requirement for valid invoices
4. **currency_required**: Currency must be specified
   - *Rationale*: Necessary for financial processing

**Type/Format Rules (3 rules):**
5. **date_format_valid**: Dates must be parseable and reasonable (not in far future/past)
   - *Rationale*: Prevents data entry errors and system issues
6. **currency_valid**: Currency must be in known set (EUR, USD, GBP, INR, etc.)
   - *Rationale*: Ensures compatibility with payment systems
7. **amounts_non_negative**: All monetary amounts must be >= 0
   - *Rationale*: Negative invoices should use credit notes instead

**Business Rules (3 rules):**
8. **line_items_sum_matches**: Sum of line item totals ≈ net_total (within 0.5% tolerance)
   - *Rationale*: Detects calculation errors or extraction issues
9. **tax_calculation_valid**: net_total + tax_amount ≈ gross_total (within 0.01 tolerance)
   - *Rationale*: Ensures mathematical consistency
10. **due_date_after_invoice**: due_date must be on or after invoice_date
    - *Rationale*: Logically impossible to have due date before invoice date

**Anomaly/Duplicate Rules (2 rules):**
11. **no_duplicate_invoices**: No duplicate invoice (same invoice_number + seller_name + invoice_date)
    - *Rationale*: Prevents double-payment and accounting errors
12. **reasonable_amounts**: Gross total should be within reasonable range (0.01 to 1,000,000)
    - *Rationale*: Flags potential extraction errors or fraud

## Architecture

### Project Structure
```
invoice-qc-service/
├── invoice_qc/
│   ├── __init__.py
│   ├── extractor.py          # PDF extraction using AI
│   ├── validator.py           # Validation rules engine
│   ├── cli.py                 # CLI interface
│   └── api.py                 # FastAPI application
├── frontend/
│   ├── index.html             # Web QC Console
│   └── app.js                 # Frontend logic
├── pdfs/                      # Sample invoice PDFs
├── .env                       # Environment variables
├── requirements.txt           # Python dependencies
└── README.md
```

### System Flow

```
┌─────────────┐
│  PDF Files  │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────┐
│  Extractor (AI-Powered)     │
│  - pdfplumber for text      │
│  - Llama 3.3 70B via Groq   │
│  - Structured JSON output   │
└──────┬──────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│  Validator                  │
│  - 12 validation rules      │
│  - Per-invoice results      │
│  - Aggregated summary       │
└──────┬──────────────────────┘
       │
       ├──────────────┬──────────────┐
       ▼              ▼              ▼
   ┌──────┐      ┌──────┐      ┌──────────┐
   │ CLI  │      │ API  │      │ Web UI   │
   └──────┘      └──────┘      └──────────┘
```

### Component Details

**Extraction Pipeline:**
- Uses `pdfplumber` to extract raw text from PDFs
- Sends text to Llama 3.3 70B (via Groq API) with structured prompt
- AI returns JSON matching our invoice schema
- Handles extraction errors gracefully with null values

**Validation Core:**
- Rule-based validation engine
- Each rule is a separate function for maintainability
- Collects all errors per invoice (doesn't stop at first error)
- Generates summary statistics across all invoices

**CLI:**
- Three commands: `extract`, `validate`, `full-run`
- Uses `argparse` for argument parsing
- Outputs JSON files and human-readable summaries
- Exit code 1 if validation fails

**API:**
- FastAPI with automatic OpenAPI docs
- Endpoints: `/health`, `/validate-json`, `/extract-and-validate-pdfs`
- CORS enabled for frontend integration
- Handles file uploads and JSON payloads

**Frontend:**
- Vanilla HTML/CSS/JavaScript (no build step needed)
- Upload PDFs or paste JSON
- Real-time validation via API
- Color-coded results with filtering

## Setup & Installation

### Prerequisites
- Python 3.9+
- pip or uv package manager

### Installation Steps

1. **Clone the repository**
```bash
git clone <repo-url>
cd invoice-qc-service
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Copy .env.example to .env and add your API keys
cp .env.example .env
# Then edit .env and add your actual API keys
```

5. **Place sample PDFs**
```bash
# Create pdfs/ directory and add invoice PDFs
mkdir pdfs
# Download PDFs from provided SharePoint link
```

## Usage

### CLI Commands

**Extract only:**
```bash
python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted_invoices.json
```

**Validate only:**
```bash
python -m invoice_qc.cli validate --input extracted_invoices.json --report validation_report.json
```

**Full run (extract + validate):**
```bash
python -m invoice_qc.cli full-run --pdf-dir pdfs --report validation_report.json
```

### HTTP API

**Start the API server:**
```bash
uvicorn invoice_qc.api:app --reload --port 8000
```

**API Endpoints:**

1. **Health Check**
```bash
curl http://localhost:8000/health
```

2. **Validate JSON**
```bash
curl -X POST http://localhost:8000/validate-json \
  -H "Content-Type: application/json" \
  -d @extracted_invoices.json
```

3. **Extract and Validate PDFs**
```bash
curl -X POST http://localhost:8000/extract-and-validate-pdfs \
  -F "files=@pdfs/invoice1.pdf" \
  -F "files=@pdfs/invoice2.pdf"
```

**Interactive API Docs:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Web UI

1. **Start the API server** (if not already running)
```bash
uvicorn invoice_qc.api:app --reload --port 8000
```

2. **Open the web interface**
```bash
# Open frontend/index.html in your browser
# Or use a simple HTTP server:
python -m http.server 8080 --directory frontend
# Then visit: http://localhost:8080
```

3. **Using the QC Console:**
   - Upload PDF files or paste JSON data
   - Click "Process" to validate
   - View results with color-coded status
   - Filter by valid/invalid invoices
   - Click on invoices to see detailed errors

## AI Usage Notes

### Tools Used
- **ChatGPT/Claude**: Architecture planning, code structure design
- **GitHub Copilot**: Code completion, boilerplate generation
- **Groq API (Llama 3.3 70B)**: Invoice data extraction from PDF text

### Specific Use Cases

1. **FastAPI Scaffolding**: Used AI to generate initial API structure with proper CORS and file upload handling
2. **Regex Patterns**: AI helped create regex patterns for date and currency extraction (as fallback)
3. **Validation Logic**: AI suggested validation rule structure, but I refined the tolerance levels based on real-world needs
4. **Frontend Design**: Used AI for initial HTML/CSS layout

### AI Limitations Encountered

**Example 1: PDF Extraction Logic**
- **AI Suggestion**: Use simple regex patterns to extract all fields
- **Problem**: Too brittle, failed on varied invoice formats
- **My Solution**: Switched to AI-powered extraction using Llama 3.3 70B with structured prompts, much more robust

**Example 2: Validation Tolerance**
- **AI Suggestion**: Exact match for line item totals (tolerance = 0)
- **Problem**: Floating-point arithmetic and rounding causes false positives
- **My Solution**: Added 0.5% tolerance for line items, 0.01 for tax calculations

**Example 3: Error Handling**
- **AI Suggestion**: Raise exceptions on validation failures
- **Problem**: Would stop processing after first error
- **My Solution**: Collect all errors per invoice, continue processing entire batch

## Integration into Larger Systems

### API Integration
Other services can integrate via REST API:
```python
import requests

# After document processing pipeline
response = requests.post(
    "http://invoice-qc-service:8000/extract-and-validate-pdfs",
    files=[("files", open("invoice.pdf", "rb"))]
)
validation_results = response.json()
```

### Queue-Based Processing
```python
# Example: RabbitMQ/Celery integration
@celery.task
def process_invoice(pdf_path):
    # Extract
    invoice_data = extract_invoice(pdf_path)
    # Validate
    validation_result = validate_invoice(invoice_data)
    # Store results
    db.save_validation_result(validation_result)
```

### Containerization
```dockerfile
# Dockerfile (example)
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "invoice_qc.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Future Enhancements
- **Database Integration**: Store extraction results and validation history
- **Webhook Support**: Notify external systems on validation completion
- **Batch Processing**: Queue-based processing for high volume
- **ML Model Training**: Use validated data to improve extraction accuracy
- **Multi-tenant Support**: Separate validation rules per client

## Assumptions & Limitations

### Assumptions
1. PDFs are text-based (not scanned images requiring OCR)
2. Invoices follow standard B2B format with common fields
3. Line items are presented in table format
4. Currency codes follow ISO 4217 standard
5. Dates are in common formats (YYYY-MM-DD, DD/MM/YYYY, etc.)

### Known Limitations
1. **AI API Dependency**: Requires internet connection and Groq API availability
2. **Rate Limits**: Groq free tier has rate limits (30 requests/minute)
3. **Complex Layouts**: May struggle with highly unusual invoice formats
4. **Language Support**: Optimized for English invoices
5. **Large Files**: Very large PDFs (>10MB) may timeout
6. **Concurrent Processing**: CLI processes sequentially, not parallelized

### Edge Cases Not Handled
- Scanned/image-based PDFs (would need OCR)
- Multi-currency invoices
- Credit notes (negative amounts)
- Partial payments or installments
- Non-standard tax structures (multiple tax rates per invoice)

## Video Demonstration

**Video Link**: [Upload your video to Google Drive and add the link here]

**Instructions for creating the video**:
1. Record a 10-20 minute screen recording with audio
2. Upload to Google Drive
3. Set sharing permissions to "Anyone with Link (Public)"
4. Add the link above

**Suggested Video Contents** (10-20 minutes):
1. **Introduction** (2 min)
   - Project overview
   - Problem statement
   - Solution approach

2. **Architecture Walkthrough** (3 min)
   - System design
   - Component overview
   - Data flow diagram

3. **Code Walkthrough** (5 min)
   - Extraction logic (extractor.py)
   - Validation rules (validator.py)
   - API endpoints (api.py)
   - CLI interface (cli.py)

4. **Live Demonstration** (7 min)
   - Setup and installation
   - CLI usage (extract, validate, full-run)
   - API testing (Swagger UI)
   - Web UI walkthrough
   - Show validation results

5. **Integration & Future Work** (3 min)
   - How to integrate into larger systems
   - Deployment considerations
   - Future enhancements
   - Q&A preparation

## License

MIT License - Feel free to use for educational purposes.

## Contact

For questions or issues, please open a GitHub issue or contact the development team.
