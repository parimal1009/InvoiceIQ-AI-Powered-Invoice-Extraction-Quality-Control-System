@echo off
echo Starting Invoice QC Service API...
echo.
echo API will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.

uvicorn invoice_qc.api:app --reload --port 8000
