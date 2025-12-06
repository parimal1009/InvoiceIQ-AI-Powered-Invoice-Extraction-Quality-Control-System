"""
Command-Line Interface for Invoice QC Service
"""

import sys
import json
import argparse
from pathlib import Path
from typing import Optional

from invoice_qc.extractor import extract_invoices
from invoice_qc.validator import validate_invoices


def print_summary(validation_results: dict):
    """Print human-readable summary to stdout."""
    summary = validation_results.get("summary", {})
    
    print("\n" + "="*60)
    print("INVOICE VALIDATION SUMMARY")
    print("="*60)
    print(f"Total Invoices:   {summary.get('total_invoices', 0)}")
    print(f"Valid Invoices:   {summary.get('valid_invoices', 0)} ✓")
    print(f"Invalid Invoices: {summary.get('invalid_invoices', 0)} ✗")
    print(f"Validation Rate:  {summary.get('validation_rate', '0%')}")
    
    error_counts = summary.get("error_counts", {})
    if error_counts:
        print("\nTop Error Types:")
        sorted_errors = sorted(error_counts.items(), key=lambda x: x[1], reverse=True)
        for error, count in sorted_errors[:10]:
            print(f"  • {error}: {count}")
    
    print("="*60 + "\n")


def cmd_extract(args):
    """Handle extract command."""
    print(f"Extracting invoices from: {args.pdf_dir}")
    
    try:
        invoices = extract_invoices(args.pdf_dir, args.output)
        print(f"\n✓ Successfully extracted {len(invoices)} invoices")
        return 0
    except Exception as e:
        print(f"\n✗ Error during extraction: {e}", file=sys.stderr)
        return 1


def cmd_validate(args):
    """Handle validate command."""
    print(f"Validating invoices from: {args.input}")
    
    try:
        # Load invoices
        with open(args.input, 'r', encoding='utf-8') as f:
            invoices = json.load(f)
        
        print(f"Loaded {len(invoices)} invoices")
        
        # Validate
        results = validate_invoices(invoices, args.report)
        
        # Print summary
        print_summary(results)
        
        # Exit with error code if there are invalid invoices
        if results["summary"]["invalid_invoices"] > 0:
            return 1
        
        return 0
        
    except FileNotFoundError:
        print(f"\n✗ Error: File not found: {args.input}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"\n✗ Error: Invalid JSON in {args.input}: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"\n✗ Error during validation: {e}", file=sys.stderr)
        return 1


def cmd_full_run(args):
    """Handle full-run command (extract + validate)."""
    print(f"Running full pipeline on: {args.pdf_dir}")
    
    try:
        # Extract
        print("\n[1/2] Extracting invoices...")
        invoices = extract_invoices(args.pdf_dir)
        
        if not invoices:
            print("\n✗ No invoices extracted", file=sys.stderr)
            return 1
        
        # Validate
        print(f"\n[2/2] Validating {len(invoices)} invoices...")
        results = validate_invoices(invoices, args.report)
        
        # Print summary
        print_summary(results)
        
        # Exit with error code if there are invalid invoices
        if results["summary"]["invalid_invoices"] > 0:
            return 1
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Error during full run: {e}", file=sys.stderr)
        return 1


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Invoice QC Service - Extract and validate invoice data from PDFs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract only
  python -m invoice_qc.cli extract --pdf-dir pdfs --output extracted.json
  
  # Validate only
  python -m invoice_qc.cli validate --input extracted.json --report report.json
  
  # Full pipeline
  python -m invoice_qc.cli full-run --pdf-dir pdfs --report report.json
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # Extract command
    extract_parser = subparsers.add_parser(
        "extract",
        help="Extract invoice data from PDFs"
    )
    extract_parser.add_argument(
        "--pdf-dir",
        required=True,
        help="Directory containing PDF files"
    )
    extract_parser.add_argument(
        "--output",
        required=True,
        help="Output JSON file path"
    )
    
    # Validate command
    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate extracted invoice data"
    )
    validate_parser.add_argument(
        "--input",
        required=True,
        help="Input JSON file with extracted invoices"
    )
    validate_parser.add_argument(
        "--report",
        required=True,
        help="Output validation report JSON file"
    )
    
    # Full-run command
    fullrun_parser = subparsers.add_parser(
        "full-run",
        help="Extract and validate in one step"
    )
    fullrun_parser.add_argument(
        "--pdf-dir",
        required=True,
        help="Directory containing PDF files"
    )
    fullrun_parser.add_argument(
        "--report",
        required=True,
        help="Output validation report JSON file"
    )
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Execute command
    if args.command == "extract":
        return cmd_extract(args)
    elif args.command == "validate":
        return cmd_validate(args)
    elif args.command == "full-run":
        return cmd_full_run(args)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
