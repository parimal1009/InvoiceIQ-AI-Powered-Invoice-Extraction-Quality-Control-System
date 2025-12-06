"""
Setup script for Invoice QC Service
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="invoice-qc-service",
    version="1.0.0",
    author="Your Name",
    description="Invoice Extraction & Quality Control Service",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.9",
    install_requires=[
        "fastapi>=0.109.0",
        "uvicorn>=0.27.0",
        "pdfplumber>=0.10.3",
        "python-multipart>=0.0.6",
        "python-dotenv>=1.0.0",
        "groq>=0.4.1",
        "pydantic>=2.5.3",
    ],
    entry_points={
        "console_scripts": [
            "invoice-qc=invoice_qc.cli:main",
        ],
    },
)
