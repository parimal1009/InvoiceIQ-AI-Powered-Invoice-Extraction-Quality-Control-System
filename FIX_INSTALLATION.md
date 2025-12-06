# 🔧 Fix Installation Issues

## Issue: Pydantic-Core Rust Compilation Error

If you see this error:
```
error: metadata-generation-failed
× Encountered error while generating package metadata.
╰─> pydantic-core
```

This happens because Python 3.13 is very new and some packages don't have pre-built wheels yet.

---

## ✅ Solution 1: Use Updated Requirements (RECOMMENDED)

I've updated `requirements.txt` to use newer versions with better Python 3.13 support.

### Try installing again:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## ✅ Solution 2: Install Packages Individually

If Solution 1 doesn't work, install packages one by one:

```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install core packages
pip install fastapi
pip install "uvicorn[standard]"
pip install pdfplumber
pip install python-multipart
pip install python-dotenv
pip install groq

# Pydantic will be installed as a dependency
```

---

## ✅ Solution 3: Use Python 3.11 (Most Reliable)

Python 3.13 is very new. For best compatibility, use Python 3.11:

### Windows:
1. Download Python 3.11 from: https://www.python.org/downloads/
2. Install it
3. Create new virtual environment:
```cmd
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Check your Python version:
```bash
python --version
```

---

## ✅ Solution 4: Install Pre-built Wheels

Try installing with pre-built wheels only (no compilation):

```bash
pip install --upgrade pip
pip install --only-binary :all: -r requirements.txt
```

If that fails, install without binary restrictions:
```bash
pip install --no-binary pydantic-core -r requirements.txt
```

---

## ✅ Solution 5: Use Conda (Alternative)

If pip continues to fail, try conda:

```bash
# Install conda from: https://docs.conda.io/en/latest/miniconda.html

# Create environment
conda create -n invoice-qc python=3.11
conda activate invoice-qc

# Install packages
pip install -r requirements.txt
```

---

## 🧪 Verify Installation

After successful installation, verify:

```bash
# Check installed packages
pip list

# Should see:
# fastapi
# uvicorn
# pdfplumber
# groq
# pydantic
# python-dotenv
# python-multipart

# Run verification
python verify_setup.py
```

---

## 🎯 Quick Fix Commands (Copy & Paste)

### Option A: Try updated requirements
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Option B: Manual installation
```bash
pip install --upgrade pip
pip install fastapi uvicorn[standard] pdfplumber python-multipart python-dotenv groq
```

### Option C: Force latest versions
```bash
pip install --upgrade pip
pip install --upgrade fastapi uvicorn pdfplumber python-multipart python-dotenv groq pydantic
```

---

## 📊 What Each Package Does

| Package | Purpose | Required? |
|---------|---------|-----------|
| fastapi | REST API framework | ✅ Yes |
| uvicorn | ASGI server | ✅ Yes |
| pdfplumber | PDF text extraction | ✅ Yes |
| groq | AI API client | ✅ Yes |
| pydantic | Data validation | ✅ Yes (dependency) |
| python-dotenv | Environment variables | ✅ Yes |
| python-multipart | File uploads | ✅ Yes |

---

## 🔍 Troubleshooting Specific Errors

### Error: "Rust not found"
**Cause**: pydantic-core needs Rust compiler for Python 3.13

**Solutions**:
1. Use Python 3.11 instead (recommended)
2. Install Rust from https://rustup.rs/
3. Use newer package versions (already in updated requirements.txt)

### Error: "Microsoft Visual C++ required"
**Cause**: Some packages need C++ compiler on Windows

**Solution**:
1. Install Visual Studio Build Tools: https://visualstudio.microsoft.com/downloads/
2. Or use Python 3.11 with pre-built wheels

### Error: "No matching distribution found"
**Cause**: Package not available for your Python version

**Solution**:
```bash
# Check Python version
python --version

# Use Python 3.11 if you have 3.13
py -3.11 -m venv venv
```

---

## ✅ Recommended Installation Steps

### Step 1: Check Python Version
```bash
python --version
```

**If Python 3.13**: Consider using Python 3.11 for better compatibility

**If Python 3.11 or 3.12**: Perfect! Continue below

### Step 2: Create Fresh Virtual Environment
```bash
# Remove old venv if exists
rmdir /s venv  # Windows
rm -rf venv    # Linux/Mac

# Create new venv
python -m venv venv

# Activate
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### Step 3: Upgrade pip
```bash
python -m pip install --upgrade pip
```

### Step 4: Install Requirements
```bash
pip install -r requirements.txt
```

### Step 5: Verify
```bash
python verify_setup.py
```

---

## 🚀 Alternative: Skip Installation Issues

If you continue having issues, you can still use the system:

### Use Docker Instead
```bash
# No Python installation needed!
docker-compose up -d

# Access:
# API: http://localhost:8000
# Frontend: http://localhost:8080
```

### Or Use Online Python Environment
- Google Colab
- Replit
- GitHub Codespaces

---

## 📝 Current Status

After running the updated requirements:

```bash
pip install -r requirements.txt
```

You should see:
```
Successfully installed fastapi-X.X.X uvicorn-X.X.X ...
```

If you still see errors, try **Solution 2** (individual installation) or **Solution 3** (Python 3.11).

---

## 💡 Pro Tips

1. **Always use virtual environment** - Prevents conflicts
2. **Upgrade pip first** - `pip install --upgrade pip`
3. **Use Python 3.11** - Best compatibility for this project
4. **Check Python version** - `python --version`
5. **Clear pip cache if needed** - `pip cache purge`

---

## 🆘 Still Having Issues?

If none of the solutions work:

1. **Check your Python version**: `python --version`
   - Recommended: Python 3.11.x
   - Supported: Python 3.9 - 3.12
   - Experimental: Python 3.13

2. **Try Docker**: No Python installation needed
   ```bash
   docker-compose up -d
   ```

3. **Manual package installation**: Install each package separately
   ```bash
   pip install fastapi
   pip install uvicorn
   # ... etc
   ```

4. **Use a different machine**: Try on another computer or cloud environment

---

## ✅ Success Indicators

You'll know installation succeeded when:

- ✅ No error messages during `pip install`
- ✅ `pip list` shows all required packages
- ✅ `python verify_setup.py` passes all checks
- ✅ `python -m invoice_qc.cli --help` works
- ✅ No import errors when running scripts

---

## 📞 Next Steps After Successful Installation

Once installation succeeds:

1. **Verify setup**: `python verify_setup.py`
2. **Generate sample data**: `python generate_sample_invoices.py`
3. **Test CLI**: `python -m invoice_qc.cli validate --input sample_invoices.json --report report.json`
4. **Start API**: `uvicorn invoice_qc.api:app --reload`
5. **Start Frontend**: `python -m http.server 8080 --directory frontend`

---

**Good luck! The updated requirements.txt should work better with Python 3.13.** 🚀
