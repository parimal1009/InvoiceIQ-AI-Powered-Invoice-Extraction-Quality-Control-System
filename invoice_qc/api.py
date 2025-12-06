"""
FastAPI HTTP API for Invoice QC Service
"""

import os
import tempfile
from typing import List
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from invoice_qc.extractor import InvoiceExtractor
from invoice_qc.validator import InvoiceValidator


# Pydantic models
class InvoiceData(BaseModel):
    """Model for invoice data."""
    invoice_number: str = None
    invoice_date: str = None
    due_date: str = None
    seller_name: str = None
    seller_address: str = None
    seller_tax_id: str = None
    buyer_name: str = None
    buyer_address: str = None
    buyer_tax_id: str = None
    currency: str = None
    net_total: float = None
    tax_amount: float = None
    gross_total: float = None
    payment_terms: str = None
    external_reference: str = None
    line_items: List[dict] = []

    class Config:
        extra = "allow"  # Allow additional fields


# Initialize FastAPI app
app = FastAPI(
    title="Invoice QC Service API",
    description="Extract and validate invoice data from PDFs",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "Invoice QC Service",
        "version": "1.0.0"
    }


@app.post("/validate-json")
async def validate_json(invoices: List[dict]):
    """
    Validate a list of invoice JSON objects.
    
    Args:
        invoices: List of invoice dictionaries
    
    Returns:
        Validation results with summary
    """
    try:
        validator = InvoiceValidator()
        results = validator.validate_batch(invoices)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Validation error: {str(e)}")


@app.post("/extract-and-validate-pdfs")
async def extract_and_validate_pdfs(files: List[UploadFile] = File(...)):
    """
    Extract data from uploaded PDFs and validate.
    
    Args:
        files: List of PDF files
    
    Returns:
        Extracted data and validation results
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")
    
    # Check file types
    for file in files:
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type: {file.filename}. Only PDF files are allowed."
            )
    
    try:
        extractor = InvoiceExtractor()
        validator = InvoiceValidator()
        
        invoices = []
        
        # Process each uploaded file
        for file in files:
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                content = await file.read()
                tmp_file.write(content)
                tmp_path = tmp_file.name
            
            try:
                # Extract text
                text = extractor.extract_text_from_pdf(tmp_path)
                
                if not text:
                    invoices.append(extractor._empty_invoice(file.filename))
                    continue
                
                # Extract structured data
                invoice_data = extractor.extract_invoice_data(text, file.filename)
                invoices.append(invoice_data)
                
            finally:
                # Clean up temp file
                try:
                    os.unlink(tmp_path)
                except:
                    pass
        
        # Validate all invoices
        validation_results = validator.validate_batch(invoices)
        
        return {
            "extracted_invoices": invoices,
            "validation": validation_results
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Processing error: {str(e)}"
        )


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "service": "Invoice QC Service API",
        "version": "1.0.0",
        "endpoints": {
            "health": "GET /health",
            "validate_json": "POST /validate-json",
            "extract_and_validate": "POST /extract-and-validate-pdfs",
            "docs": "GET /docs",
            "redoc": "GET /redoc"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
