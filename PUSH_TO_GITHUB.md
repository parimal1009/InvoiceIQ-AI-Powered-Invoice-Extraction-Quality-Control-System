# 🚀 Push Code to GitHub

## Quick Start (Automated)

### Windows
```cmd
push_to_github.bat
```

### Linux/Mac
```bash
chmod +x push_to_github.sh
./push_to_github.sh
```

This will automatically:
1. Initialize git repository
2. Add all files
3. Commit with message
4. Add remote repository
5. Push to GitHub

---

## Manual Steps (If Automated Fails)

### Step 1: Initialize Git Repository

```bash
git init
```

### Step 2: Configure Git (First Time Only)

```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

Or globally:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Add All Files

```bash
git add .
```

### Step 4: Create Initial Commit

```bash
git commit -m "Initial commit: Invoice QC Service - AI-powered invoice extraction and validation system"
```

### Step 5: Add Remote Repository

```bash
git remote add origin https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git
```

### Step 6: Push to GitHub

```bash
git branch -M main
git push -u origin main
```

**You'll be prompted for GitHub credentials:**
- Username: Your GitHub username
- Password: Your GitHub personal access token (not your password!)

---

## 🔑 GitHub Authentication

### Option 1: Personal Access Token (Recommended)

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token"
3. Select scopes: `repo`, `workflow`
4. Copy the token
5. Use as password when pushing

### Option 2: SSH Key

1. Generate SSH key:
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
```

2. Add to GitHub: https://github.com/settings/keys

3. Use SSH URL:
```bash
git remote add origin git@github.com:parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git
```

### Option 3: GitHub CLI

```bash
# Install from: https://cli.github.com/
gh auth login
git push
```

---

## ✅ Verify Push Success

After pushing, verify:

1. **Visit your repository**:
   https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System

2. **Check files are there**:
   - Should see all Python files
   - Should see README.md
   - Should see all documentation

3. **Check commit history**:
   - Click "Commits"
   - Should see your initial commit

---

## 📋 What Gets Pushed

### Included ✅
- All Python code (`invoice_qc/`)
- Frontend files (`frontend/`)
- Documentation (all `.md` files)
- Configuration files (`.env`, `requirements.txt`, etc.)
- Test scripts
- Helper scripts

### Excluded ❌ (by .gitignore)
- `venv/` - Virtual environment
- `__pycache__/` - Python cache
- `.pyc` files
- Generated reports
- IDE files (`.vscode/`, `.idea/`)

---

## 🔄 After First Push

### Update README with Video Link

1. Edit `README.md`
2. Find the "Video Demonstration" section
3. Replace `[Upload your video to Google Drive and add the link here]` with your video link
4. Commit and push:

```bash
git add README.md
git commit -m "Add video demonstration link"
git push
```

### Add Collaborators

1. Go to repository settings
2. Click "Collaborators"
3. Add: `deeplogicaitech` and `csvinay`

---

## 🆘 Troubleshooting

### Error: "Repository not found"
**Solution**: 
- Verify repository URL is correct
- Check repository exists on GitHub
- Verify you have access

### Error: "Authentication failed"
**Solution**:
- Use personal access token (not password)
- Check token has `repo` scope
- Regenerate token if expired

### Error: "fatal: not a git repository"
**Solution**:
```bash
git init
git remote add origin https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git
```

### Error: "branch 'main' set up to track 'origin/main'"
**Solution**: This is normal! Just means branch is tracking remote.

### Error: "Updates were rejected"
**Solution**:
```bash
git pull origin main
git push origin main
```

---

## 📊 Check Git Status

```bash
# See current status
git status

# See commit history
git log

# See remote URL
git remote -v

# See branches
git branch -a
```

---

## 🔐 Security Notes

### Never Commit
- Real API keys (use `.env` which is in `.gitignore`)
- Passwords or tokens
- Private data

### Already Protected
- `.env` file is in `.gitignore`
- `venv/` is in `.gitignore`
- `__pycache__/` is in `.gitignore`

---

## 📝 Commit Message Format

Good commit messages:
```
Initial commit: Invoice QC Service - AI-powered extraction and validation
Add video demonstration link
Fix validation tolerance issue
Update documentation
```

---

## 🎯 Complete Workflow

```bash
# 1. Initialize (first time only)
git init

# 2. Configure (first time only)
git config user.name "Your Name"
git config user.email "your@email.com"

# 3. Add files
git add .

# 4. Commit
git commit -m "Initial commit: Invoice QC Service"

# 5. Add remote (first time only)
git remote add origin https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System.git

# 6. Push
git branch -M main
git push -u origin main

# 7. Verify
# Visit: https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System
```

---

## ✨ After Successful Push

1. ✅ Repository created
2. ✅ All code uploaded
3. ✅ Documentation visible
4. ✅ Ready for sharing

### Next Steps:
1. Add video link to README
2. Add collaborators
3. Share repository link
4. Submit for review

---

## 🎉 You're Done!

Your code is now on GitHub! 

**Repository URL**:
https://github.com/parimal1009/InvoiceIQ-AI-Powered-Invoice-Extraction-Quality-Control-System

**Share this link for submission!** 🚀
