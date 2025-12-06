"""
PDF Invoice Extraction Module using AI (Llama 3.3 70B via Groq)
"""

import os
import json
import pdfplumber
from pathlib import Path
from typing import List, Dict, Any, Optional
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class InvoiceExtractor:
    """Extracts structured invoice data from PDFs using AI."""
    
    def __init__(self):
        """Initialize the extractor with Groq API client."""
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract raw text from a PDF file."""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() or ""
                return text.strip()
        except Exception as e:
            print(f"Error extracting text from {pdf_path}: {e}")
            return ""
    
    def extract_invoice_data(self, pdf_text: str, filename: str) -> Dict[str, Any]:
        """Use AI to extract structured invoice data from text."""
        
        prompt = f"""You are an expert invoice data extraction system. Extract structured data from the following invoice text.

Invoice Text:
{pdf_text}

Extract the following fields and return ONLY a valid JSON object (no markdown, no explanation):

{{
  "invoice_number": "string or null",
  "invoice_date": "YYYY-MM-DD or null",
  "due_date": "YYYY-MM-DD or null",
  "seller_name": "string or null",
  "seller_address": "string or null",
  "seller_tax_id": "string or null",
  "buyer_name": "string or null",
  "buyer_address": "string or null",
  "buyer_tax_id": "string or null",
  "currency": "EUR/USD/GBP/INR or null",
  "net_total": number or null,
  "tax_amount": number or null,
  "gross_total": number or null,
  "payment_terms": "string or null",
  "external_reference": "string or null",
  "line_items": [
    {{
      "description": "string",
      "quantity": number,
      "unit_price": number,
      "line_total": number
    }}
  ]
}}

Rules:
- Extract dates in YYYY-MM-DD format
- Convert all amounts to numbers (no currency symbols)
- If a field is not found, use null
- Extract all line items from tables
- Return ONLY valid JSON, no other text"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a precise invoice data extraction system. Always return valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=2000
            )
            
            result_text = response.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            if result_text.startswith("```"):
                result_text = result_text.split("```")[1]
                if result_text.startswith("json"):
                    result_text = result_text[4:]
                result_text = result_text.strip()
            
            invoice_data = json.loads(result_text)
            invoice_data["_source_file"] = filename
            
            return invoice_data
            
        except json.JSONDecodeError as e:
            print(f"Error parsing AI response for {filename}: {e}")
            return self._empty_invoice(filename)
        except Exception as e:
            print(f"Error calling AI API for {filename}: {e}")
            return self._empty_invoice(filename)
    
    def _empty_invoice(self, filename: str) -> Dict[str, Any]:
        """Return an empty invoice structure when extraction fails."""
        return {
            "invoice_number": None,
            "invoice_date": None,
            "due_date": None,
            "seller_name": None,
            "seller_address": None,
            "seller_tax_id": None,
            "buyer_name": None,
            "buyer_address": None,
            "buyer_tax_id": None,
            "currency": None,
            "net_total": None,
            "tax_amount": None,
            "gross_total": None,
            "payment_terms": None,
            "external_reference": None,
            "line_items": [],
            "_source_file": filename,
            "_extraction_error": True
        }
    
    def extract_from_directory(self, pdf_dir: str) -> List[Dict[str, Any]]:
        """Extract invoice data from all PDFs in a directory."""
        pdf_path = Path(pdf_dir)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"Directory not found: {pdf_dir}")
        
        pdf_files = list(pdf_path.glob("*.pdf"))
        
        if not pdf_files:
            print(f"No PDF files found in {pdf_dir}")
            return []
        
        print(f"Found {len(pdf_files)} PDF files")
        invoices = []
        
        for pdf_file in pdf_files:
            print(f"Processing: {pdf_file.name}")
            
            # Extract text
            text = self.extract_text_from_pdf(str(pdf_file))
            
            if not text:
                print(f"  ⚠ No text extracted from {pdf_file.name}")
                invoices.append(self._empty_invoice(pdf_file.name))
                continue
            
            # Extract structured data using AI
            invoice_data = self.extract_invoice_data(text, pdf_file.name)
            invoices.append(invoice_data)
            print(f"  ✓ Extracted: {invoice_data.get('invoice_number', 'N/A')}")
        
        return invoices
    
    def save_to_json(self, invoices: List[Dict[str, Any]], output_path: str):
        """Save extracted invoices to a JSON file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(invoices, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Saved {len(invoices)} invoices to {output_path}")


def extract_invoices(pdf_dir: str, output_path: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Convenience function to extract invoices from a directory.
    
    Args:
        pdf_dir: Path to directory containing PDF files
        output_path: Optional path to save JSON output
    
    Returns:
        List of extracted invoice dictionaries
    """
    extractor = InvoiceExtractor()
    invoices = extractor.extract_from_directory(pdf_dir)
    
    if output_path:
        extractor.save_to_json(invoices, output_path)
    
    return invoices
