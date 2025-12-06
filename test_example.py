"""
Example script demonstrating the Invoice QC Service usage
"""

import json
from invoice_qc.extractor import extract_invoices
from invoice_qc.validator import validate_invoices


def main():
    print("="*70)
    print("Invoice QC Service - Example Usage")
    print("="*70)
    
    # Example 1: Extract from PDFs
    print("\n[Example 1] Extracting invoices from PDFs...")
    print("-" * 70)
    
    try:
        invoices = extract_invoices("pdfs", "extracted_invoices.json")
        print(f"✓ Extracted {len(invoices)} invoices")
        
        # Show first invoice
        if invoices:
            print("\nFirst invoice preview:")
            print(json.dumps(invoices[0], indent=2)[:500] + "...")
    
    except FileNotFoundError:
        print("⚠ PDFs directory not found. Please create 'pdfs/' and add invoice PDFs.")
        print("Creating sample invoice data for demonstration...")
        
        # Create sample data
        invoices = [
            {
                "invoice_number": "INV-2024-001",
                "invoice_date": "2024-01-15",
                "due_date": "2024-02-15",
                "seller_name": "ACME Corporation",
                "seller_address": "123 Business St, City",
                "seller_tax_id": "DE123456789",
                "buyer_name": "Example GmbH",
                "buyer_address": "456 Client Ave, Town",
                "buyer_tax_id": "DE987654321",
                "currency": "EUR",
                "net_total": 1000.00,
                "tax_amount": 190.00,
                "gross_total": 1190.00,
                "payment_terms": "Net 30",
                "external_reference": "PO-2024-100",
                "line_items": [
                    {
                        "description": "Professional Services",
                        "quantity": 10,
                        "unit_price": 100.00,
                        "line_total": 1000.00
                    }
                ]
            },
            {
                "invoice_number": "INV-2024-002",
                "invoice_date": "2024-01-20",
                "due_date": "2024-01-15",  # Invalid: due before invoice
                "seller_name": "Tech Solutions Ltd",
                "seller_address": None,  # Missing
                "seller_tax_id": "GB123456789",
                "buyer_name": "",  # Empty - invalid
                "buyer_address": "789 Customer Rd",
                "buyer_tax_id": "GB987654321",
                "currency": "USD",
                "net_total": 500.00,
                "tax_amount": 50.00,
                "gross_total": 600.00,  # Mismatch: should be 550
                "payment_terms": "Net 15",
                "external_reference": None,
                "line_items": []
            }
        ]
        
        # Save sample data
        with open("extracted_invoices.json", "w") as f:
            json.dump(invoices, f, indent=2)
        print("✓ Created sample invoice data")
    
    # Example 2: Validate invoices
    print("\n[Example 2] Validating invoices...")
    print("-" * 70)
    
    results = validate_invoices(invoices, "validation_report.json")
    
    # Display summary
    summary = results["summary"]
    print(f"\nValidation Summary:")
    print(f"  Total Invoices:   {summary['total_invoices']}")
    print(f"  Valid:            {summary['valid_invoices']} ✓")
    print(f"  Invalid:          {summary['invalid_invoices']} ✗")
    print(f"  Success Rate:     {summary['validation_rate']}")
    
    # Show error breakdown
    if summary['error_counts']:
        print(f"\nError Breakdown:")
        for error, count in sorted(summary['error_counts'].items(), 
                                   key=lambda x: x[1], reverse=True):
            print(f"  • {error}: {count}")
    
    # Show detailed results for invalid invoices
    print("\n[Example 3] Detailed validation results...")
    print("-" * 70)
    
    for result in results["results"]:
        if not result["is_valid"]:
            print(f"\n❌ Invoice: {result['invoice_id']}")
            print(f"   Source: {result['source_file']}")
            print(f"   Errors:")
            for error in result["errors"]:
                print(f"     - {error}")
    
    print("\n" + "="*70)
    print("Example completed successfully!")
    print("="*70)
    print("\nGenerated files:")
    print("  • extracted_invoices.json - Extracted invoice data")
    print("  • validation_report.json - Full validation report")
    print("\nNext steps:")
    print("  1. Start API: uvicorn invoice_qc.api:app --reload")
    print("  2. Open frontend: frontend/index.html")
    print("  3. Try CLI: python -m invoice_qc.cli --help")


if __name__ == "__main__":
    main()
