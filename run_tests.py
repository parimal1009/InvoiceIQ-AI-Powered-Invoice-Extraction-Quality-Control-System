"""
Comprehensive test suite for Invoice QC Service
"""

import json
import sys
from invoice_qc.validator import InvoiceValidator


def test_validation_rules():
    """Test all validation rules."""
    print("="*70)
    print("Testing Validation Rules")
    print("="*70)
    
    validator = InvoiceValidator()
    test_cases = []
    
    # Test 1: Valid invoice
    test_cases.append({
        "name": "Valid Invoice",
        "invoice": {
            "invoice_number": "INV-001",
            "invoice_date": "2024-01-15",
            "due_date": "2024-02-15",
            "seller_name": "ACME Corp",
            "seller_address": "123 St",
            "seller_tax_id": "DE123",
            "buyer_name": "Client Inc",
            "buyer_address": "456 Ave",
            "buyer_tax_id": "DE456",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
            "payment_terms": "Net 30",
            "line_items": [
                {"description": "Item", "quantity": 1, "unit_price": 100.0, "line_total": 100.0}
            ]
        },
        "expected_valid": True
    })
    
    # Test 2: Missing invoice number
    test_cases.append({
        "name": "Missing Invoice Number",
        "invoice": {
            "invoice_number": None,
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        "expected_valid": False,
        "expected_errors": ["missing_field: invoice_number"]
    })
    
    # Test 3: Invalid currency
    test_cases.append({
        "name": "Invalid Currency",
        "invoice": {
            "invoice_number": "INV-002",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "XYZ",  # Invalid
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        "expected_valid": False,
        "expected_errors": ["invalid_currency: XYZ"]
    })
    
    # Test 4: Tax calculation mismatch
    test_cases.append({
        "name": "Tax Calculation Mismatch",
        "invoice": {
            "invoice_number": "INV-003",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 120.0,  # Should be 119.0
        },
        "expected_valid": False
    })
    
    # Test 5: Due date before invoice date
    test_cases.append({
        "name": "Due Date Before Invoice Date",
        "invoice": {
            "invoice_number": "INV-004",
            "invoice_date": "2024-02-15",
            "due_date": "2024-01-15",  # Before invoice date
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        "expected_valid": False,
        "expected_errors": ["business_rule_failed: due_date_before_invoice_date"]
    })
    
    # Test 6: Negative amount
    test_cases.append({
        "name": "Negative Amount",
        "invoice": {
            "invoice_number": "INV-005",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": -100.0,  # Negative
            "tax_amount": 19.0,
            "gross_total": -81.0,
        },
        "expected_valid": False,
        "expected_errors": ["negative_amount: net_total"]
    })
    
    # Test 7: Line items sum mismatch
    test_cases.append({
        "name": "Line Items Sum Mismatch",
        "invoice": {
            "invoice_number": "INV-006",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
            "line_items": [
                {"description": "Item", "quantity": 1, "unit_price": 50.0, "line_total": 50.0}
                # Sum is 50, but net_total is 100
            ]
        },
        "expected_valid": False
    })
    
    # Run tests
    passed = 0
    failed = 0
    
    for test in test_cases:
        print(f"\n[Test] {test['name']}")
        result = validator.validate_invoice(test['invoice'])
        
        if result['is_valid'] == test['expected_valid']:
            print(f"  ✓ PASS - Valid: {result['is_valid']}")
            passed += 1
        else:
            print(f"  ✗ FAIL - Expected valid={test['expected_valid']}, got {result['is_valid']}")
            failed += 1
        
        if result['errors']:
            print(f"  Errors: {result['errors']}")
    
    print("\n" + "="*70)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("="*70)
    
    return failed == 0


def test_batch_validation():
    """Test batch validation with duplicates."""
    print("\n" + "="*70)
    print("Testing Batch Validation (Duplicate Detection)")
    print("="*70)
    
    validator = InvoiceValidator()
    
    invoices = [
        {
            "invoice_number": "INV-100",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        {
            "invoice_number": "INV-100",  # Duplicate
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        }
    ]
    
    results = validator.validate_batch(invoices)
    
    # Check if duplicate was detected
    duplicate_found = any(
        "duplicate_invoice" in error 
        for result in results['results'] 
        for error in result['errors']
    )
    
    if duplicate_found:
        print("✓ PASS - Duplicate invoice detected")
        return True
    else:
        print("✗ FAIL - Duplicate invoice not detected")
        return False


def test_summary_generation():
    """Test summary statistics generation."""
    print("\n" + "="*70)
    print("Testing Summary Generation")
    print("="*70)
    
    validator = InvoiceValidator()
    
    invoices = [
        {  # Valid
            "invoice_number": "INV-200",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        {  # Invalid - missing buyer
            "invoice_number": "INV-201",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 119.0,
        },
        {  # Invalid - wrong total
            "invoice_number": "INV-202",
            "invoice_date": "2024-01-15",
            "seller_name": "ACME Corp",
            "buyer_name": "Client Inc",
            "currency": "EUR",
            "net_total": 100.0,
            "tax_amount": 19.0,
            "gross_total": 120.0,
        }
    ]
    
    results = validator.validate_batch(invoices)
    summary = results['summary']
    
    print(f"\nSummary:")
    print(f"  Total: {summary['total_invoices']}")
    print(f"  Valid: {summary['valid_invoices']}")
    print(f"  Invalid: {summary['invalid_invoices']}")
    print(f"  Rate: {summary['validation_rate']}")
    
    if summary['total_invoices'] == 3 and summary['valid_invoices'] == 1 and summary['invalid_invoices'] == 2:
        print("\n✓ PASS - Summary statistics correct")
        return True
    else:
        print("\n✗ FAIL - Summary statistics incorrect")
        return False


def main():
    """Run all tests."""
    print("\n" + "="*70)
    print("INVOICE QC SERVICE - TEST SUITE")
    print("="*70)
    
    all_passed = True
    
    # Run test suites
    all_passed &= test_validation_rules()
    all_passed &= test_batch_validation()
    all_passed &= test_summary_generation()
    
    # Final result
    print("\n" + "="*70)
    if all_passed:
        print("✓ ALL TESTS PASSED")
        print("="*70)
        return 0
    else:
        print("✗ SOME TESTS FAILED")
        print("="*70)
        return 1


if __name__ == "__main__":
    sys.exit(main())
