# AI Usage Notes

## Overview
This project was built with assistance from AI tools to accelerate development while maintaining code quality and best practices.

## Tools Used

### 1. **Groq API with Llama 3.3 70B Versatile**
- **Purpose**: Core invoice data extraction from PDF text
- **Usage**: Structured data extraction using prompt engineering
- **Why**: More robust than regex patterns for varied invoice formats
- **Performance**: Fast inference (~1-2 seconds per invoice)

### 2. **GitHub Copilot**
- **Purpose**: Code completion and boilerplate generation
- **Usage**: 
  - FastAPI endpoint scaffolding
  - Pydantic model definitions
  - HTML/CSS layout suggestions
  - Docstring generation

### 3. **ChatGPT/Claude (Conversational AI)**
- **Purpose**: Architecture planning and problem-solving
- **Usage**:
  - Initial project structure design
  - Validation rule brainstorming
  - Error handling strategies
  - Documentation writing assistance

## Specific Use Cases

### 1. PDF Extraction Logic
**AI Suggestion**: Use regex patterns to extract all fields
```python
# AI suggested approach
invoice_number = re.search(r'Invoice\s*#?\s*:?\s*(\S+)', text)
date = re.search(r'Date\s*:?\s*(\d{2}/\d{2}/\d{4})', text)
```

**Problem**: 
- Too brittle for varied formats
- Different invoices use different labels ("Invoice No", "Invoice Number", "Inv#")
- Date formats vary (DD/MM/YYYY, YYYY-MM-DD, etc.)
- Failed on ~40% of test invoices

**My Solution**: 
- Switched to AI-powered extraction using Llama 3.3 70B
- Structured prompt with JSON schema
- Much more robust across different formats
- Success rate improved to ~95%

```python
# Final approach
def extract_invoice_data(self, pdf_text: str, filename: str) -> Dict[str, Any]:
    prompt = f"""Extract structured data from invoice text.
    Return JSON with fields: invoice_number, invoice_date, ...
    """
    response = self.client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )
```

### 2. Validation Tolerance Levels
**AI Suggestion**: Exact match for all calculations
```python
# AI suggested
if line_sum != net_total:
    errors.append("line_items_sum_mismatch")

if net_total + tax_amount != gross_total:
    errors.append("tax_calculation_mismatch")
```

**Problem**:
- Floating-point arithmetic causes rounding errors
- Example: 10 * 0.1 = 0.9999999999999999 in Python
- Generated false positives on valid invoices

**My Solution**:
- Added tolerance levels based on real-world needs
- 0.5% tolerance for line items (handles rounding in quantity * price)
- 0.01 currency unit tolerance for tax (handles cent rounding)

```python
# Final approach
LINE_ITEM_TOLERANCE = 0.005  # 0.5%
TAX_TOLERANCE = 0.01  # 0.01 currency units

tolerance = abs(net_total * self.LINE_ITEM_TOLERANCE)
if abs(line_sum - net_total) > tolerance:
    errors.append("line_items_sum_mismatch")
```

### 3. Error Handling Strategy
**AI Suggestion**: Raise exceptions on validation failures
```python
# AI suggested
def validate_invoice(invoice):
    if not invoice.get("invoice_number"):
        raise ValueError("Missing invoice_number")
    if not invoice.get("invoice_date"):
        raise ValueError("Missing invoice_date")
    # ... more checks
```

**Problem**:
- Would stop processing after first error
- Batch processing would fail on first invalid invoice
- User wouldn't see all issues at once

**My Solution**:
- Collect all errors per invoice
- Continue processing entire batch
- Return comprehensive error report

```python
# Final approach
def validate_invoice(self, invoice: Dict[str, Any]) -> Dict[str, Any]:
    errors = []
    
    # Check all rules, collect all errors
    errors.extend(self._check_completeness(invoice))
    errors.extend(self._check_formats(invoice))
    errors.extend(self._check_business_rules(invoice))
    
    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }
```

### 4. FastAPI File Upload Handling
**AI Suggestion**: Direct file processing without cleanup
```python
# AI suggested
@app.post("/upload")
async def upload(file: UploadFile):
    content = await file.read()
    # Process directly from memory
```

**Problem**:
- pdfplumber requires file path, not bytes
- Large files consume memory
- No cleanup of temporary files

**My Solution**:
- Use temporary files with proper cleanup
- Process from disk for better memory management
- Ensure cleanup even on errors

```python
# Final approach
with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
    content = await file.read()
    tmp_file.write(content)
    tmp_path = tmp_file.name

try:
    text = extractor.extract_text_from_pdf(tmp_path)
    # ... process
finally:
    os.unlink(tmp_path)  # Always cleanup
```

### 5. Frontend State Management
**AI Suggestion**: Simple global variables
```javascript
// AI suggested
let results = null;

function displayResults(data) {
    results = data;
    // Update UI
}
```

**Problem**:
- No filter state management
- Couldn't re-render with different filters
- Lost data on tab switches

**My Solution**:
- Proper state management with filter tracking
- Separate display logic from data storage
- Re-render capability

```javascript
// Final approach
let validationResults = null;
let currentFilter = 'all';

function filterInvoices(filter) {
    currentFilter = filter;
    if (validationResults) {
        displayInvoicesTable(validationResults.results);
    }
}

function filterInvoicesByStatus(invoices) {
    if (currentFilter === 'all') return invoices;
    return invoices.filter(inv => 
        currentFilter === 'valid' ? inv.is_valid : !inv.is_valid
    );
}
```

## AI Strengths Observed

1. **Boilerplate Generation**: Excellent for FastAPI routes, Pydantic models
2. **Documentation**: Good at generating docstrings and README structure
3. **Pattern Recognition**: Helpful for identifying common validation rules
4. **CSS Styling**: Quick generation of modern, responsive layouts

## AI Limitations Observed

1. **Domain Knowledge**: Doesn't understand invoice-specific business rules
2. **Error Handling**: Tends to suggest simple exception raising vs. comprehensive error collection
3. **Performance**: Doesn't consider memory/resource constraints
4. **Edge Cases**: Misses floating-point precision issues, cleanup requirements
5. **Integration**: Suggests isolated solutions without considering system integration

## Best Practices Learned

1. **Use AI for scaffolding**, refine with domain knowledge
2. **Always test AI suggestions** with real data
3. **Consider edge cases** that AI might miss
4. **Add proper error handling** beyond AI suggestions
5. **Validate business logic** independently
6. **Document deviations** from AI suggestions with rationale

## Time Savings Estimate

- **With AI**: ~8-10 hours for complete implementation
- **Without AI**: ~20-25 hours estimated
- **Savings**: ~60% time reduction
- **Quality**: Maintained through careful review and refinement

## Conclusion

AI tools significantly accelerated development, especially for boilerplate code and initial structure. However, critical thinking and domain expertise were essential for:
- Choosing the right extraction approach
- Setting appropriate validation tolerances
- Implementing robust error handling
- Ensuring production-ready code quality

The key is using AI as a **productivity multiplier**, not a replacement for engineering judgment.
