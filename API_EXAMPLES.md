# API Usage Examples

## REST API Examples

### Base URL
```
http://localhost:8000
```

## 1. Health Check

### cURL
```bash
curl http://localhost:8000/health
```

### PowerShell
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/health" -Method GET
```

### Python
```python
import requests

response = requests.get("http://localhost:8000/health")
print(response.json())
```

### Expected Response
```json
{
  "status": "ok",
  "service": "Invoice QC Service",
  "version": "1.0.0"
}
```

## 2. Validate JSON

### cURL (Windows)
```bash
curl -X POST http://localhost:8000/validate-json ^
  -H "Content-Type: application/json" ^
  -d @sample_invoices.json
```

### cURL (Linux/Mac)
```bash
curl -X POST http://localhost:8000/validate-json \
  -H "Content-Type: application/json" \
  -d @sample_invoices.json
```

### PowerShell
```powershell
$json = Get-Content sample_invoices.json -Raw
$headers = @{
    "Content-Type" = "application/json"
}
Invoke-RestMethod -Uri "http://localhost:8000/validate-json" `
    -Method POST `
    -Headers $headers `
    -Body $json
```

### Python
```python
import requests
import json

with open('sample_invoices.json', 'r') as f:
    invoices = json.load(f)

response = requests.post(
    "http://localhost:8000/validate-json",
    json=invoices
)

results = response.json()
print(f"Total: {results['summary']['total_invoices']}")
print(f"Valid: {results['summary']['valid_invoices']}")
print(f"Invalid: {results['summary']['invalid_invoices']}")
```

### JavaScript (Fetch)
```javascript
fetch('http://localhost:8000/validate-json', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(invoices)
})
.then(response => response.json())
.then(data => console.log(data));
```

### Expected Response
```json
{
  "results": [
    {
      "invoice_id": "INV-001",
      "source_file": "unknown",
      "is_valid": true,
      "errors": [],
      "invoice_data": { ... }
    }
  ],
  "summary": {
    "total_invoices": 10,
    "valid_invoices": 7,
    "invalid_invoices": 3,
    "validation_rate": "70.0%",
    "error_counts": {
      "missing_field: buyer_name": 2,
      "business_rule_failed: tax_calculation_mismatch": 1
    }
  }
}
```

## 3. Extract and Validate PDFs

### cURL (Windows)
```bash
curl -X POST http://localhost:8000/extract-and-validate-pdfs ^
  -F "files=@pdfs/invoice1.pdf" ^
  -F "files=@pdfs/invoice2.pdf"
```

### cURL (Linux/Mac)
```bash
curl -X POST http://localhost:8000/extract-and-validate-pdfs \
  -F "files=@pdfs/invoice1.pdf" \
  -F "files=@pdfs/invoice2.pdf"
```

### PowerShell
```powershell
$files = @(
    @{
        name = 'files'
        filename = 'invoice1.pdf'
        filepath = 'pdfs/invoice1.pdf'
    },
    @{
        name = 'files'
        filename = 'invoice2.pdf'
        filepath = 'pdfs/invoice2.pdf'
    }
)

# Note: PowerShell multipart/form-data is complex
# Recommend using Python or curl for file uploads
```

### Python
```python
import requests

files = [
    ('files', open('pdfs/invoice1.pdf', 'rb')),
    ('files', open('pdfs/invoice2.pdf', 'rb'))
]

response = requests.post(
    "http://localhost:8000/extract-and-validate-pdfs",
    files=files
)

results = response.json()
print("Extracted Invoices:", len(results['extracted_invoices']))
print("Validation Summary:", results['validation']['summary'])
```

### JavaScript (Fetch with FormData)
```javascript
const formData = new FormData();
formData.append('files', fileInput.files[0]);
formData.append('files', fileInput.files[1]);

fetch('http://localhost:8000/extract-and-validate-pdfs', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

### Expected Response
```json
{
  "extracted_invoices": [
    {
      "invoice_number": "INV-2024-001",
      "invoice_date": "2024-01-15",
      "seller_name": "ACME Corporation",
      "buyer_name": "Example GmbH",
      "currency": "EUR",
      "gross_total": 1190.0,
      ...
    }
  ],
  "validation": {
    "results": [ ... ],
    "summary": { ... }
  }
}
```

## 4. Interactive API Documentation

### Swagger UI
```
http://localhost:8000/docs
```

Features:
- Interactive API testing
- Request/response examples
- Schema documentation
- Try it out functionality

### ReDoc
```
http://localhost:8000/redoc
```

Features:
- Clean documentation layout
- Detailed schema information
- Code examples
- Search functionality

## Error Handling

### 400 Bad Request
```json
{
  "detail": "No files provided"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Processing error: <error message>"
}
```

## Rate Limiting

The Groq API has rate limits:
- **Free Tier**: 30 requests per minute
- **Paid Tier**: Higher limits available

If you hit rate limits, you'll see:
```json
{
  "detail": "Rate limit exceeded. Please try again later."
}
```

## Best Practices

### 1. Batch Processing
Process multiple invoices in one request:
```python
# Good: Single request with multiple files
files = [('files', open(f, 'rb')) for f in pdf_files]
response = requests.post(url, files=files)

# Avoid: Multiple requests for each file
for pdf_file in pdf_files:
    response = requests.post(url, files=[('files', open(pdf_file, 'rb'))])
```

### 2. Error Handling
Always handle errors:
```python
try:
    response = requests.post(url, json=data)
    response.raise_for_status()
    results = response.json()
except requests.exceptions.RequestException as e:
    print(f"API Error: {e}")
```

### 3. Timeouts
Set appropriate timeouts:
```python
response = requests.post(
    url,
    json=data,
    timeout=30  # 30 seconds
)
```

### 4. Async Processing
For large batches, consider async:
```python
import asyncio
import aiohttp

async def process_invoice(session, invoice):
    async with session.post(url, json=[invoice]) as response:
        return await response.json()

async def process_batch(invoices):
    async with aiohttp.ClientSession() as session:
        tasks = [process_invoice(session, inv) for inv in invoices]
        return await asyncio.gather(*tasks)
```

## Integration Examples

### Webhook Integration
```python
def process_invoice_webhook(pdf_path):
    """Process invoice and send results to webhook."""
    files = [('files', open(pdf_path, 'rb'))]
    
    # Extract and validate
    response = requests.post(
        "http://localhost:8000/extract-and-validate-pdfs",
        files=files
    )
    results = response.json()
    
    # Send to webhook
    webhook_url = "https://your-webhook.com/invoice-results"
    requests.post(webhook_url, json=results)
```

### Queue Integration (Celery)
```python
from celery import Celery

app = Celery('invoice_processor')

@app.task
def process_invoice_task(pdf_path):
    """Celery task for invoice processing."""
    files = [('files', open(pdf_path, 'rb'))]
    
    response = requests.post(
        "http://localhost:8000/extract-and-validate-pdfs",
        files=files
    )
    
    return response.json()
```

### Scheduled Processing (Cron)
```python
import schedule
import time

def process_daily_invoices():
    """Process all invoices in a directory."""
    pdf_files = Path('incoming/').glob('*.pdf')
    
    for pdf_file in pdf_files:
        files = [('files', open(pdf_file, 'rb'))]
        response = requests.post(
            "http://localhost:8000/extract-and-validate-pdfs",
            files=files
        )
        
        # Move processed file
        pdf_file.rename(f'processed/{pdf_file.name}')

# Run daily at 2 AM
schedule.every().day.at("02:00").do(process_daily_invoices)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## Testing the API

### Using Postman

1. **Import Collection**:
   - Create new collection "Invoice QC API"
   - Add requests for each endpoint

2. **Set Environment Variables**:
   - `base_url`: http://localhost:8000

3. **Test Endpoints**:
   - GET {{base_url}}/health
   - POST {{base_url}}/validate-json
   - POST {{base_url}}/extract-and-validate-pdfs

### Using HTTPie

```bash
# Health check
http GET localhost:8000/health

# Validate JSON
http POST localhost:8000/validate-json < sample_invoices.json

# Upload PDFs
http -f POST localhost:8000/extract-and-validate-pdfs \
  files@pdfs/invoice1.pdf \
  files@pdfs/invoice2.pdf
```

## Performance Tips

1. **Batch Size**: Process 10-20 invoices per request for optimal performance
2. **Timeout**: Set timeout to 5-10 seconds per invoice
3. **Retry Logic**: Implement exponential backoff for rate limits
4. **Caching**: Cache validation results for duplicate invoices
5. **Async**: Use async requests for parallel processing

## Security Considerations

1. **API Keys**: Store API keys in environment variables
2. **HTTPS**: Use HTTPS in production
3. **Authentication**: Add authentication for production use
4. **Input Validation**: API validates all inputs
5. **File Size Limits**: Limit PDF file sizes (default: 10MB)

---

For more examples, see the interactive documentation at http://localhost:8000/docs
