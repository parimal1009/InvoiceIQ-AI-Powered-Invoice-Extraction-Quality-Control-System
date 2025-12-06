# Installation Guide

## Complete Installation Instructions

### Prerequisites

Before you begin, ensure you have:
- **Python 3.9 or higher** installed
- **pip** package manager
- **Git** (for cloning the repository)
- **Internet connection** (for AI API access)

### Step-by-Step Installation

#### 1. Clone or Download the Repository

```bash
# If using Git
git clone <repository-url>
cd invoice-qc-service

# Or download and extract the ZIP file
```

#### 2. Create Virtual Environment (Recommended)

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- fastapi (REST API framework)
- uvicorn (ASGI server)
- pdfplumber (PDF processing)
- python-multipart (file uploads)
- python-dotenv (environment variables)
- groq (AI API client)
- pydantic (data validation)

#### 4. Verify Installation

```bash
python verify_setup.py
```

This script checks:
- Python version
- Project structure
- Required packages
- Environment variables
- Configuration files

#### 5. Configure Environment Variables

Create a `.env` file with your API keys:

```env
GROQ_API_KEY="your_groq_api_key_here"
HF_TOKEN="your_hugging_face_token_here"
```

See `.env.example` for configuration template.

**Note**: These are provided for the assignment. In production, use your own API keys.

#### 6. Prepare Sample Data

**Option A: Download Real Invoices**
```bash
# Create pdfs directory
mkdir pdfs

# Download sample invoices from the provided SharePoint link
# Place them in the pdfs/ directory
```

**Option B: Generate Sample Data**
```bash
# Generate sample invoice JSON data
python generate_sample_invoices.py

# This creates sample_invoices.json with 20 test invoices
```

#### 7. Test the Installation

```bash
# Run the test suite
python run_tests.py

# Run the example script
python test_example.py
```

### Verification Checklist

After installation, verify:

- [ ] Python 3.9+ is installed
- [ ] Virtual environment is activated
- [ ] All packages are installed (`pip list`)
- [ ] `.env` file exists with API keys
- [ ] `verify_setup.py` passes all checks
- [ ] `run_tests.py` passes all tests
- [ ] Project structure is complete

### Quick Test

Run this quick test to ensure everything works:

```bash
# Generate sample data
python generate_sample_invoices.py

# Validate the sample data
python -m invoice_qc.cli validate --input sample_invoices.json --report test_report.json

# Check the report
type test_report.json  # Windows
cat test_report.json   # Linux/Mac
```

### Starting the Services

#### Start the API Server

**Windows:**
```cmd
run_api.bat
```

**Linux/Mac:**
```bash
uvicorn invoice_qc.api:app --reload --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

#### Start the Frontend

**Windows:**
```cmd
run_frontend.bat
```

**Linux/Mac:**
```bash
python -m http.server 8080 --directory frontend
```

The frontend will be available at:
- Frontend: http://localhost:8080

### Docker Installation (Alternative)

If you prefer Docker:

```bash
# Build and start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services will be available at:
- API: http://localhost:8000
- Frontend: http://localhost:8080

### Troubleshooting

#### Issue: "Python not found"
**Solution**: Install Python 3.9+ from python.org

#### Issue: "pip not found"
**Solution**: 
```bash
python -m ensurepip --upgrade
```

#### Issue: "Module not found"
**Solution**: 
```bash
pip install -r requirements.txt
```

#### Issue: "GROQ_API_KEY not found"
**Solution**: Ensure `.env` file exists in project root

#### Issue: "Cannot connect to API"
**Solution**: 
1. Check if API is running: `curl http://localhost:8000/health`
2. Check firewall settings
3. Ensure port 8000 is not in use

#### Issue: "PDF extraction fails"
**Solution**: 
1. Check internet connection (AI API requires internet)
2. Verify GROQ_API_KEY is valid
3. Check API rate limits

#### Issue: "Import errors"
**Solution**: 
```bash
# Reinstall packages
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### Platform-Specific Notes

#### Windows
- Use `venv\Scripts\activate` to activate virtual environment
- Use `run_api.bat` and `run_frontend.bat` for easy startup
- Use `type` instead of `cat` to view files

#### Linux/Mac
- Use `source venv/bin/activate` to activate virtual environment
- May need to use `python3` instead of `python`
- May need to use `pip3` instead of `pip`

#### Docker
- Ensure Docker and Docker Compose are installed
- On Windows, use Docker Desktop
- On Linux, install docker and docker-compose packages

### Uninstallation

To remove the project:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows

# Remove the project directory
cd ..
rm -rf invoice-qc-service  # Linux/Mac
rmdir /s invoice-qc-service  # Windows
```

### Getting Help

If you encounter issues:

1. Check the **Troubleshooting** section above
2. Review **QUICKSTART.md** for common commands
3. Check **README.md** for detailed documentation
4. Run `python verify_setup.py` to diagnose issues
5. Check the logs for error messages

### Next Steps

After successful installation:

1. **Read QUICKSTART.md** for a 5-minute tutorial
2. **Run test_example.py** to see the system in action
3. **Try the CLI** with sample data
4. **Start the API** and explore the docs
5. **Open the Web UI** and upload test invoices
6. **Read PROJECT_SUMMARY.md** for architecture details

### System Requirements

**Minimum:**
- Python 3.9+
- 2 GB RAM
- 500 MB disk space
- Internet connection

**Recommended:**
- Python 3.11+
- 4 GB RAM
- 1 GB disk space
- Stable internet connection

### Dependencies

The project uses these main dependencies:

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | 0.109.0 | REST API framework |
| uvicorn | 0.27.0 | ASGI server |
| pdfplumber | 0.10.3 | PDF text extraction |
| python-multipart | 0.0.6 | File upload handling |
| python-dotenv | 1.0.0 | Environment variables |
| groq | 0.4.1 | AI API client |
| pydantic | 2.5.3 | Data validation |

### License

This project is provided under the MIT License for educational purposes.

### Support

For questions or issues during installation:
- Check the documentation files
- Run the verification script
- Review error messages carefully
- Ensure all prerequisites are met

---

**Installation Complete!** 🎉

You're now ready to use the Invoice QC Service. Start with the QUICKSTART.md guide for a quick tutorial.
