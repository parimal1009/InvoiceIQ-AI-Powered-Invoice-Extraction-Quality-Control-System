"""
Invoice Validation Module - Implements comprehensive validation rules
"""

import json
from datetime import datetime
from typing import List, Dict, Any, Tuple
from collections import defaultdict


class InvoiceValidator:
    """Validates invoice data against business rules."""
    
    VALID_CURRENCIES = {"EUR", "USD", "GBP", "INR", "JPY", "CHF", "CAD", "AUD"}
    MIN_AMOUNT = 0.01
    MAX_AMOUNT = 1_000_000.0
    LINE_ITEM_TOLERANCE = 0.005  # 0.5%
    TAX_TOLERANCE = 0.01  # 0.01 currency units
    
    def __init__(self):
        """Initialize validator."""
        self.seen_invoices = set()
    
    def validate_invoice(self, invoice: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate a single invoice against all rules.
        
        Returns:
            Dictionary with validation results
        """
        errors = []
        invoice_id = invoice.get("invoice_number", "UNKNOWN")
        
        # Completeness rules
        errors.extend(self._check_completeness(invoice))
        
        # Type/Format rules
        errors.extend(self._check_formats(invoice))
        
        # Business rules
        errors.extend(self._check_business_rules(invoice))
        
        # Anomaly rules
        errors.extend(self._check_anomalies(invoice))
        
        # Duplicate check
        errors.extend(self._check_duplicates(invoice))
        
        return {
            "invoice_id": invoice_id,
            "source_file": invoice.get("_source_file", "unknown"),
            "is_valid": len(errors) == 0,
            "errors": errors,
            "invoice_data": invoice
        }
    
    def _check_completeness(self, invoice: Dict[str, Any]) -> List[str]:
        """Check completeness rules."""
        errors = []
        
        # Rule 1: invoice_number_required
        if not invoice.get("invoice_number"):
            errors.append("missing_field: invoice_number")
        
        # Rule 2: invoice_date_required
        if not invoice.get("invoice_date"):
            errors.append("missing_field: invoice_date")
        
        # Rule 3: parties_required
        if not invoice.get("seller_name"):
            errors.append("missing_field: seller_name")
        if not invoice.get("buyer_name"):
            errors.append("missing_field: buyer_name")
        
        # Rule 4: currency_required
        if not invoice.get("currency"):
            errors.append("missing_field: currency")
        
        return errors
    
    def _check_formats(self, invoice: Dict[str, Any]) -> List[str]:
        """Check type and format rules."""
        errors = []
        
        # Rule 5: date_format_valid
        for date_field in ["invoice_date", "due_date"]:
            date_value = invoice.get(date_field)
            if date_value:
                if not self._is_valid_date(date_value):
                    errors.append(f"invalid_format: {date_field}")
        
        # Rule 6: currency_valid
        currency = invoice.get("currency")
        if currency and currency not in self.VALID_CURRENCIES:
            errors.append(f"invalid_currency: {currency}")
        
        # Rule 7: amounts_non_negative
        for amount_field in ["net_total", "tax_amount", "gross_total"]:
            amount = invoice.get(amount_field)
            if amount is not None and amount < 0:
                errors.append(f"negative_amount: {amount_field}")
        
        return errors
    
    def _check_business_rules(self, invoice: Dict[str, Any]) -> List[str]:
        """Check business logic rules."""
        errors = []
        
        # Rule 8: line_items_sum_matches
        line_items = invoice.get("line_items", [])
        net_total = invoice.get("net_total")
        
        if line_items and net_total is not None:
            line_sum = sum(item.get("line_total", 0) for item in line_items)
            tolerance = abs(net_total * self.LINE_ITEM_TOLERANCE)
            
            if abs(line_sum - net_total) > tolerance:
                errors.append(f"business_rule_failed: line_items_sum_mismatch (expected: {net_total}, got: {line_sum})")
        
        # Rule 9: tax_calculation_valid
        net_total = invoice.get("net_total")
        tax_amount = invoice.get("tax_amount")
        gross_total = invoice.get("gross_total")
        
        if all(v is not None for v in [net_total, tax_amount, gross_total]):
            expected_gross = net_total + tax_amount
            if abs(expected_gross - gross_total) > self.TAX_TOLERANCE:
                errors.append(f"business_rule_failed: tax_calculation_mismatch (net: {net_total} + tax: {tax_amount} != gross: {gross_total})")
        
        # Rule 10: due_date_after_invoice
        invoice_date = invoice.get("invoice_date")
        due_date = invoice.get("due_date")
        
        if invoice_date and due_date:
            try:
                inv_dt = datetime.fromisoformat(invoice_date)
                due_dt = datetime.fromisoformat(due_date)
                
                if due_dt < inv_dt:
                    errors.append("business_rule_failed: due_date_before_invoice_date")
            except ValueError:
                pass  # Already caught by format validation
        
        return errors
    
    def _check_anomalies(self, invoice: Dict[str, Any]) -> List[str]:
        """Check for anomalies."""
        errors = []
        
        # Rule 12: reasonable_amounts
        gross_total = invoice.get("gross_total")
        if gross_total is not None:
            if gross_total < self.MIN_AMOUNT or gross_total > self.MAX_AMOUNT:
                errors.append(f"anomaly: unreasonable_amount (gross_total: {gross_total})")
        
        return errors
    
    def _check_duplicates(self, invoice: Dict[str, Any]) -> List[str]:
        """Check for duplicate invoices."""
        errors = []
        
        # Rule 11: no_duplicate_invoices
        invoice_number = invoice.get("invoice_number")
        seller_name = invoice.get("seller_name")
        invoice_date = invoice.get("invoice_date")
        
        if all([invoice_number, seller_name, invoice_date]):
            key = (invoice_number, seller_name, invoice_date)
            
            if key in self.seen_invoices:
                errors.append(f"duplicate_invoice: {invoice_number}")
            else:
                self.seen_invoices.add(key)
        
        return errors
    
    def _is_valid_date(self, date_str: str) -> bool:
        """Check if date string is valid and reasonable."""
        try:
            date = datetime.fromisoformat(date_str)
            
            # Check reasonable range (1900 to 2100)
            if date.year < 1900 or date.year > 2100:
                return False
            
            return True
        except (ValueError, AttributeError):
            return False
    
    def validate_batch(self, invoices: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Validate a batch of invoices and return results with summary.
        
        Returns:
            Dictionary with per-invoice results and summary
        """
        self.seen_invoices.clear()  # Reset duplicate tracking
        
        results = []
        for invoice in invoices:
            result = self.validate_invoice(invoice)
            results.append(result)
        
        summary = self._generate_summary(results)
        
        return {
            "results": results,
            "summary": summary
        }
    
    def _generate_summary(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics from validation results."""
        total = len(results)
        valid = sum(1 for r in results if r["is_valid"])
        invalid = total - valid
        
        # Count error types
        error_counts = defaultdict(int)
        for result in results:
            for error in result["errors"]:
                error_counts[error] += 1
        
        return {
            "total_invoices": total,
            "valid_invoices": valid,
            "invalid_invoices": invalid,
            "validation_rate": f"{(valid/total*100):.1f}%" if total > 0 else "0%",
            "error_counts": dict(error_counts)
        }
    
    def save_report(self, validation_results: Dict[str, Any], output_path: str):
        """Save validation report to JSON file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(validation_results, f, indent=2, ensure_ascii=False)
        print(f"✓ Validation report saved to {output_path}")


def validate_invoices(invoices: List[Dict[str, Any]], output_path: str = None) -> Dict[str, Any]:
    """
    Convenience function to validate invoices.
    
    Args:
        invoices: List of invoice dictionaries
        output_path: Optional path to save validation report
    
    Returns:
        Validation results with summary
    """
    validator = InvoiceValidator()
    results = validator.validate_batch(invoices)
    
    if output_path:
        validator.save_report(results, output_path)
    
    return results
