"""
Generate sample invoice JSON data for testing
"""

import json
from datetime import datetime, timedelta
import random


def generate_sample_invoices(count=10):
    """Generate sample invoice data for testing."""
    
    companies = [
        ("ACME Corporation", "123 Business St, Berlin", "DE123456789"),
        ("Tech Solutions GmbH", "456 Innovation Ave, Munich", "DE234567890"),
        ("Global Services Ltd", "789 Enterprise Rd, Hamburg", "DE345678901"),
        ("Digital Systems AG", "321 Tech Park, Frankfurt", "DE456789012"),
    ]
    
    clients = [
        ("Example Industries", "111 Client St, Stuttgart", "DE987654321"),
        ("Sample Company GmbH", "222 Customer Ave, Cologne", "DE876543210"),
        ("Test Corporation", "333 Buyer Blvd, Düsseldorf", "DE765432109"),
        ("Demo Enterprises", "444 Partner Way, Leipzig", "DE654321098"),
    ]
    
    products = [
        ("Professional Services", 100, 150),
        ("Software License", 500, 1000),
        ("Consulting Hours", 80, 200),
        ("Technical Support", 50, 100),
        ("Training Session", 200, 500),
        ("Development Work", 120, 250),
    ]
    
    invoices = []
    base_date = datetime(2024, 1, 1)
    
    for i in range(count):
        # Random dates
        invoice_date = base_date + timedelta(days=random.randint(0, 365))
        due_date = invoice_date + timedelta(days=random.choice([15, 30, 45, 60]))
        
        # Random companies
        seller = random.choice(companies)
        buyer = random.choice(clients)
        
        # Generate line items
        num_items = random.randint(1, 5)
        line_items = []
        net_total = 0
        
        for _ in range(num_items):
            product = random.choice(products)
            quantity = random.randint(1, 20)
            unit_price = random.uniform(product[1], product[2])
            line_total = quantity * unit_price
            
            line_items.append({
                "description": product[0],
                "quantity": quantity,
                "unit_price": round(unit_price, 2),
                "line_total": round(line_total, 2)
            })
            net_total += line_total
        
        net_total = round(net_total, 2)
        tax_rate = 0.19  # 19% VAT
        tax_amount = round(net_total * tax_rate, 2)
        gross_total = round(net_total + tax_amount, 2)
        
        # Occasionally introduce errors for testing validation
        introduce_error = random.random() < 0.3  # 30% chance of error
        
        invoice = {
            "invoice_number": f"INV-2024-{i+1:04d}",
            "invoice_date": invoice_date.strftime("%Y-%m-%d"),
            "due_date": due_date.strftime("%Y-%m-%d"),
            "seller_name": seller[0],
            "seller_address": seller[1],
            "seller_tax_id": seller[2],
            "buyer_name": buyer[0],
            "buyer_address": buyer[1],
            "buyer_tax_id": buyer[2],
            "currency": "EUR",
            "net_total": net_total,
            "tax_amount": tax_amount,
            "gross_total": gross_total,
            "payment_terms": f"Net {random.choice([15, 30, 45])}",
            "external_reference": f"PO-2024-{random.randint(1000, 9999)}",
            "line_items": line_items
        }
        
        # Introduce validation errors
        if introduce_error:
            error_type = random.choice([
                "missing_buyer",
                "wrong_total",
                "invalid_date",
                "missing_currency"
            ])
            
            if error_type == "missing_buyer":
                invoice["buyer_name"] = ""
            elif error_type == "wrong_total":
                invoice["gross_total"] = gross_total + random.uniform(1, 10)
            elif error_type == "invalid_date":
                invoice["due_date"] = (invoice_date - timedelta(days=5)).strftime("%Y-%m-%d")
            elif error_type == "missing_currency":
                invoice["currency"] = None
        
        invoices.append(invoice)
    
    return invoices


def main():
    """Generate and save sample invoices."""
    print("Generating sample invoices...")
    
    # Generate 20 sample invoices
    invoices = generate_sample_invoices(20)
    
    # Save to file
    output_file = "sample_invoices.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(invoices, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Generated {len(invoices)} sample invoices")
    print(f"✓ Saved to: {output_file}")
    
    # Show statistics
    valid_count = sum(1 for inv in invoices 
                     if inv.get("buyer_name") 
                     and inv.get("currency")
                     and inv.get("gross_total") == round(inv.get("net_total", 0) + inv.get("tax_amount", 0), 2))
    
    print(f"\nStatistics:")
    print(f"  Total invoices: {len(invoices)}")
    print(f"  Likely valid: ~{valid_count}")
    print(f"  Likely invalid: ~{len(invoices) - valid_count}")
    print(f"\nYou can now use this file for testing:")
    print(f"  python -m invoice_qc.cli validate --input {output_file} --report report.json")


if __name__ == "__main__":
    main()
