# 📋 Sample JSON Inputs for Testing

## Quick Copy-Paste Samples

---

## ✅ Sample 1: Valid Invoice (Single)

**Use this for**: Quick testing, demo

```json
[
  {
    "invoice_number": "INV-2024-001",
    "invoice_date": "2024-01-15",
    "due_date": "2024-02-15",
    "seller_name": "ACME Corporation",
    "seller_address": "123 Business Street, Berlin, Germany",
    "seller_tax_id": "DE123456789",
    "buyer_name": "Example GmbH",
    "buyer_address": "456 Client Avenue, Munich, Germany",
    "buyer_tax_id": "DE987654321",
    "currency": "EUR",
    "net_total": 1000.00,
    "tax_amount": 190.00,
    "gross_total": 1190.00,
    "payment_terms": "Net 30",
    "external_reference": "PO-2024-100",
    "line_items": [
      {
        "description": "Professional Services - Consulting",
        "quantity": 10,
        "unit_price": 100.00,
        "line_total": 1000.00
      }
    ]
  }
]
```

**Expected Result**: ✅ Valid - No errors

---

## ✅ Sample 2: Multiple Valid Invoices

**Use this for**: Batch testing

**File**: `sample_input.json` (already created)

**Contains**: 3 valid invoices

**To use**:
```cmd
# CLI
python -m invoice_qc.cli validate --input sample_input.json --report report.json

# Or copy content and paste in Web UI
```

**Expected Result**: ✅ All 3 valid

---

## ❌ Sample 3: Invoices with Errors

**Use this for**: Testing validation rules

**File**: `sample_with_errors.json` (already created)

**Contains**: 3 invoices with different errors:
1. **Invoice 1**: Missing buyer_name, due_date before invoice_date, tax calculation error
2. **Invoice 2**: Invalid currency (XYZ)
3. **Invoice 3**: Line items sum mismatch

**To use**:
```cmd
# CLI
python -m invoice_qc.cli validate --input sample_with_errors.json --report error_report.json

# Or copy content and paste in Web UI
```

**Expected Result**: ❌ All 3 invalid with specific errors

---

## 🎯 Sample 4: Minimal Valid Invoice

**Use this for**: Quick API testing

```json
[
  {
    "invoice_number": "TEST-001",
    "invoice_date": "2024-12-06",
    "due_date": "2024-12-20",
    "seller_name": "My Company",
    "buyer_name": "Customer Inc",
    "currency": "USD",
    "net_total": 100.0,
    "tax_amount": 10.0,
    "gross_total": 110.0
  }
]
```

**Expected Result**: ✅ Valid (optional fields can be null)

---

## 🧪 Sample 5: Test Each Validation Rule

### Missing Invoice Number
```json
[
  {
    "invoice_number": null,
    "invoice_date": "2024-01-15",
    "seller_name": "ACME Corp",
    "buyer_name": "Client Inc",
    "currency": "EUR",
    "net_total": 100.0,
    "tax_amount": 19.0,
    "gross_total": 119.0
  }
]
```
**Expected Error**: `missing_field: invoice_number`

### Invalid Currency
```json
[
  {
    "invoice_number": "INV-001",
    "invoice_date": "2024-01-15",
    "seller_name": "ACME Corp",
    "buyer_name": "Client Inc",
    "currency": "INVALID",
    "net_total": 100.0,
    "tax_amount": 19.0,
    "gross_total": 119.0
  }
]
```
**Expected Error**: `invalid_currency: INVALID`

### Due Date Before Invoice Date
```json
[
  {
    "invoice_number": "INV-001",
    "invoice_date": "2024-02-15",
    "due_date": "2024-01-15",
    "seller_name": "ACME Corp",
    "buyer_name": "Client Inc",
    "currency": "EUR",
    "net_total": 100.0,
    "tax_amount": 19.0,
    "gross_total": 119.0
  }
]
```
**Expected Error**: `business_rule_failed: due_date_before_invoice_date`

### Tax Calculation Mismatch
```json
[
  {
    "invoice_number": "INV-001",
    "invoice_date": "2024-01-15",
    "seller_name": "ACME Corp",
    "buyer_name": "Client Inc",
    "currency": "EUR",
    "net_total": 100.0,
    "tax_amount": 19.0,
    "gross_total": 200.0
  }
]
```
**Expected Error**: `business_rule_failed: tax_calculation_mismatch`

### Negative Amount
```json
[
  {
    "invoice_number": "INV-001",
    "invoice_date": "2024-01-15",
    "seller_name": "ACME Corp",
    "buyer_name": "Client Inc",
    "currency": "EUR",
    "net_total": -100.0,
    "tax_amount": 19.0,
    "gross_total": -81.0
  }
]
```
**Expected Error**: `negative_amount: net_total`

---

## 🌐 How to Use These Samples

### Method 1: Web UI (Easiest)
1. Open http://localhost:8080
2. Click **"Paste JSON"** tab
3. Copy any sample above
4. Paste into text area
5. Click **"✓ Validate JSON"**
6. See results!

### Method 2: API (Swagger UI)
1. Open http://localhost:8000/docs
2. Click **POST /validate-json**
3. Click **"Try it out"**
4. Paste sample JSON
5. Click **"Execute"**
6. See response!

### Method 3: CLI
```cmd
# Save sample to file (e.g., test.json)
# Then run:
python -m invoice_qc.cli validate --input test.json --report result.json

# View results
type result.json
```

### Method 4: cURL
```bash
# Windows PowerShell
$json = '[{"invoice_number":"TEST-001","invoice_date":"2024-12-06","seller_name":"ACME","buyer_name":"Client","currency":"EUR","net_total":100,"tax_amount":19,"gross_total":119}]'
Invoke-RestMethod -Uri "http://localhost:8000/validate-json" -Method POST -Body $json -ContentType "application/json"
```

---

## 📊 Expected Outputs

### Valid Invoice Output
```json
{
  "results": [
    {
      "invoice_id": "INV-2024-001",
      "source_file": "unknown",
      "is_valid": true,
      "errors": [],
      "invoice_data": { ... }
    }
  ],
  "summary": {
    "total_invoices": 1,
    "valid_invoices": 1,
    "invalid_invoices": 0,
    "validation_rate": "100.0%",
    "error_counts": {}
  }
}
```

### Invalid Invoice Output
```json
{
  "results": [
    {
      "invoice_id": "INV-ERROR-001",
      "source_file": "unknown",
      "is_valid": false,
      "errors": [
        "missing_field: buyer_name",
        "business_rule_failed: due_date_before_invoice_date",
        "business_rule_failed: tax_calculation_mismatch"
      ],
      "invoice_data": { ... }
    }
  ],
  "summary": {
    "total_invoices": 1,
    "valid_invoices": 0,
    "invalid_invoices": 1,
    "validation_rate": "0.0%",
    "error_counts": {
      "missing_field: buyer_name": 1,
      "business_rule_failed: due_date_before_invoice_date": 1,
      "business_rule_failed: tax_calculation_mismatch": 1
    }
  }
}
```

---

## 🎬 For Demo Video

Use these samples in this order:

1. **Start with valid invoice** - Show it works
2. **Show multiple valid invoices** - Demonstrate batch processing
3. **Show invoices with errors** - Demonstrate validation
4. **Show specific error cases** - Explain each validation rule

---

## 📁 Files Created

- ✅ `sample_input.json` - 3 valid invoices
- ✅ `sample_with_errors.json` - 3 invalid invoices
- ✅ `sample_invoices.json` - 20 generated invoices (from script)

---

## 🚀 Quick Test Commands

```cmd
# Test valid invoices
python -m invoice_qc.cli validate --input sample_input.json --report valid_report.json

# Test invalid invoices
python -m invoice_qc.cli validate --input sample_with_errors.json --report error_report.json

# Test generated invoices
python generate_sample_invoices.py
python -m invoice_qc.cli validate --input sample_invoices.json --report full_report.json
```

---

## 💡 Pro Tips

1. **Start simple** - Use single invoice first
2. **Test errors** - Use sample_with_errors.json to see validation
3. **Use Web UI** - Easiest way to test
4. **Check Swagger** - Interactive API testing
5. **Save outputs** - Keep reports for reference

---

**Ready to test? Copy any sample above and paste it into the Web UI!** 🎉

**Web UI**: http://localhost:8080  
**API Docs**: http://localhost:8000/docs
