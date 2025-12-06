"""
Setup Verification Script - Checks if everything is properly configured
"""

import os
import sys
from pathlib import Path


def check_file(path, description):
    """Check if a file exists."""
    if Path(path).exists():
        print(f"  ✓ {description}")
        return True
    else:
        print(f"  ✗ {description} - MISSING")
        return False


def check_directory(path, description):
    """Check if a directory exists."""
    if Path(path).is_dir():
        print(f"  ✓ {description}")
        return True
    else:
        print(f"  ✗ {description} - MISSING")
        return False


def check_env_variable(var_name):
    """Check if environment variable is set."""
    value = os.getenv(var_name)
    if value:
        print(f"  ✓ {var_name} is set")
        return True
    else:
        print(f"  ✗ {var_name} is NOT set")
        return False


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 9:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ✗ Python {version.major}.{version.minor}.{version.micro} - Need 3.9+")
        return False


def check_imports():
    """Check if required packages can be imported."""
    packages = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("pdfplumber", "pdfplumber"),
        ("groq", "Groq"),
        ("pydantic", "Pydantic"),
        ("dotenv", "python-dotenv"),
    ]
    
    all_ok = True
    for module, name in packages:
        try:
            __import__(module)
            print(f"  ✓ {name}")
        except ImportError:
            print(f"  ✗ {name} - NOT INSTALLED")
            all_ok = False
    
    return all_ok


def main():
    """Run all verification checks."""
    print("="*70)
    print("INVOICE QC SERVICE - SETUP VERIFICATION")
    print("="*70)
    
    all_checks_passed = True
    
    # Check Python version
    print("\n[1] Checking Python Version...")
    all_checks_passed &= check_python_version()
    
    # Check project structure
    print("\n[2] Checking Project Structure...")
    all_checks_passed &= check_directory("invoice_qc", "invoice_qc/ package")
    all_checks_passed &= check_directory("frontend", "frontend/ directory")
    all_checks_passed &= check_directory("ai-notes", "ai-notes/ directory")
    
    # Check core files
    print("\n[3] Checking Core Files...")
    all_checks_passed &= check_file("invoice_qc/__init__.py", "__init__.py")
    all_checks_passed &= check_file("invoice_qc/extractor.py", "extractor.py")
    all_checks_passed &= check_file("invoice_qc/validator.py", "validator.py")
    all_checks_passed &= check_file("invoice_qc/cli.py", "cli.py")
    all_checks_passed &= check_file("invoice_qc/api.py", "api.py")
    
    # Check frontend files
    print("\n[4] Checking Frontend Files...")
    all_checks_passed &= check_file("frontend/index.html", "index.html")
    all_checks_passed &= check_file("frontend/app.js", "app.js")
    
    # Check documentation
    print("\n[5] Checking Documentation...")
    all_checks_passed &= check_file("README.md", "README.md")
    all_checks_passed &= check_file("QUICKSTART.md", "QUICKSTART.md")
    all_checks_passed &= check_file("PROJECT_SUMMARY.md", "PROJECT_SUMMARY.md")
    all_checks_passed &= check_file("ai-notes/AI_USAGE_SUMMARY.md", "AI_USAGE_SUMMARY.md")
    
    # Check configuration
    print("\n[6] Checking Configuration...")
    all_checks_passed &= check_file(".env", ".env file")
    all_checks_passed &= check_file("requirements.txt", "requirements.txt")
    
    # Check environment variables
    print("\n[7] Checking Environment Variables...")
    if check_file(".env", ".env file exists"):
        from dotenv import load_dotenv
        load_dotenv()
        all_checks_passed &= check_env_variable("GROQ_API_KEY")
        all_checks_passed &= check_env_variable("HF_TOKEN")
    
    # Check Python packages
    print("\n[8] Checking Python Packages...")
    packages_ok = check_imports()
    all_checks_passed &= packages_ok
    
    if not packages_ok:
        print("\n  To install missing packages, run:")
        print("    pip install -r requirements.txt")
    
    # Check optional directories
    print("\n[9] Checking Optional Directories...")
    if not Path("pdfs").exists():
        print("  ⚠ pdfs/ directory not found (optional)")
        print("    Create it and add invoice PDFs for testing")
    else:
        pdf_count = len(list(Path("pdfs").glob("*.pdf")))
        print(f"  ✓ pdfs/ directory exists ({pdf_count} PDFs)")
    
    # Final result
    print("\n" + "="*70)
    if all_checks_passed:
        print("✓ ALL CHECKS PASSED - Setup is complete!")
        print("="*70)
        print("\nNext steps:")
        print("  1. Add invoice PDFs to pdfs/ directory")
        print("  2. Run example: python test_example.py")
        print("  3. Start API: uvicorn invoice_qc.api:app --reload")
        print("  4. Open frontend: frontend/index.html")
        print("\nFor detailed instructions, see QUICKSTART.md")
        return 0
    else:
        print("✗ SOME CHECKS FAILED - Please fix the issues above")
        print("="*70)
        print("\nCommon fixes:")
        print("  • Install packages: pip install -r requirements.txt")
        print("  • Check .env file exists with API keys")
        print("  • Ensure Python 3.9+ is installed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
