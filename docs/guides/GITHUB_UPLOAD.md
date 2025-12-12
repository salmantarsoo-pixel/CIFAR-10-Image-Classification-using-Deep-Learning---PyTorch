# GitHub Upload Guide

This guide walks you through uploading this project to GitHub.

## Prerequisites

1. **GitHub Account:** https://github.com (you have salmantarsoo-pixel)
2. **Git Installed:** https://git-scm.com/download
3. **Email Configured:** salman.tarsoo@gmail.com

## Step-by-Step Upload Instructions

### Step 1: Initialize Git Repository Locally

Open PowerShell in your project directory and run:

```powershell
# Navigate to your project
cd "C:\Users\Salman.Tarsoo\Downloads\Pytorch\Lab 4 - Image Classification with PyTorch - CIFAR-10 Dataset"

# Initialize git
git init

# Configure git with your information
git config user.name "Salman Tarsoo"
git config user.email "salman.tarsoo@gmail.com"

# Verify configuration
git config --list
```

### Step 2: Create GitHub Repository

1. **Go to GitHub:** https://github.com/salmantarsoo-pixel
2. **Click the "+" icon** → "New repository"
3. **Repository name:** `CIFAR-10-Image-Classification` (or your preferred name)
4. **Description:** `PyTorch image classification comparing Sequential and CNN architectures on CIFAR-10 dataset`
5. **Visibility:** Public (for sharing)
6. **Do NOT initialize with README** (we already have one)
7. **Click "Create repository"**

### Step 3: Add Files to Git

```powershell
# Add all files
git add .

# Verify what will be committed
git status

# Show what will be uploaded
git ls-files
```

Expected files:
```
Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
README.md
GETTING_STARTED.md
requirements.txt
.gitignore
LICENSE
.github/copilot-instructions.md
.github/workflows/ci.yml
.github/ISSUE_TEMPLATE/bug_report.yml
.github/ISSUE_TEMPLATE/feature_request.yml
docs/ARCHITECTURE.md
docs/SETUP.md
docs/TROUBLESHOOTING.md
docs/guides/GIT_SETUP.md
docs/guides/GITHUB_UPLOAD.md
docs/guides/CONTRIBUTING.md
docs/guides/SECURITY.md
```

### Step 4: Make Initial Commit

```powershell
git commit -m "Initial commit: PyTorch CIFAR-10 image classification project

- Sequential NN baseline (394K parameters)
- CIFAR10 Sequential NN (1.7M parameters)
- CNN architectures with regularization
- Training loops with loss/accuracy tracking
- Comprehensive visualization and evaluation
- Complete documentation and setup guides"
```

### Step 5: Connect to GitHub and Push

```powershell
# Add remote repository (replace USERNAME if different)
git remote add origin https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git

# Verify remote
git remote -v

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

You'll be prompted for authentication:
- **Username:** salmantarsoo-pixel
- **Password:** Use a Personal Access Token (see below)

### Step 6: Create Personal Access Token (for authentication)

1. **Go to GitHub Settings:** https://github.com/settings/tokens
2. **Click "Generate new token"** (classic)
3. **Token name:** `CIFAR-10-Upload` (or similar)
4. **Expiration:** 90 days or longer
5. **Select scopes:**
   - ✓ repo (full control of repositories)
   - ✓ write:repo_hook (access to hooks)
6. **Click "Generate token"**
7. **Copy the token** (you won't see it again!)
8. **Paste token when prompted for password** during git push

### Step 7: Verify Upload

After successful push, verify on GitHub:

```powershell
# Verify remote connection
git remote -v

# Check last commit
git log --oneline -1
```

Then visit: https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification

You should see:
- ✓ All files and folders
- ✓ README displayed as project description
- ✓ "Code" tab showing all files
- ✓ Green checkmarks if CI/CD passes

## Troubleshooting

### "fatal: not a git repository"
```powershell
# Make sure you're in correct directory
cd "C:\Users\Salman.Tarsoo\Downloads\Pytorch\Lab 4 - Image Classification with PyTorch - CIFAR-10 Dataset"
git status
```

### "fatal: remote origin already exists"
```powershell
# Remove existing remote
git remote remove origin

# Add correct remote
git remote add origin https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
```

### "Authentication failed"
```powershell
# Use personal access token, not GitHub password
# Get token from: https://github.com/settings/tokens
# Paste token when prompted for password
```

### "branch 'main' not found"
```powershell
# Create and switch to main
git checkout -b main

# Then push
git push -u origin main
```

### Large file issues
```powershell
# Check file sizes
git ls-files -z | xargs -0 du -b | sort -rn | head -10

# If notebooks too large, clear outputs:
jupyter nbconvert --to notebook --clear-output --inplace "*.ipynb"
```

## After Upload - Next Steps

### Add GitHub Profile Information

1. Go to your repository
2. Click "Settings"
3. Add topics: `pytorch`, `cifar-10`, `cnn`, `neural-networks`, `machine-learning`, `image-classification`
4. Add repository description and homepage if desired

### Enable Features

1. **Discussions:** Settings → Discussions → Enable
2. **GitHub Pages:** Settings → Pages → Deploy from main branch (optional)
3. **Branch Protection:** Settings → Branches → Add rule for main

### Monitor CI/CD

1. Go to "Actions" tab
2. Watch the CI/CD pipeline run
3. Ensure all tests pass (green checkmarks)

## Future Updates

To push future changes:

```powershell
# Make changes to files
# Edit notebooks, update documentation, etc.

# Clear notebook outputs before committing
jupyter nbconvert --to notebook --clear-output --inplace "Image Classification with PyTorch - CIFAR-10 Dataset.ipynb"
jupyter nbconvert --to notebook --clear-output --inplace "Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb"

# Stage and commit
git add .
git commit -m "Update: description of changes"

# Push
git push origin main
```

## Project Structure on GitHub

After upload, your repository will show:

```
CIFAR-10-Image-Classification/
├── README.md                    # Project overview
├── GETTING_STARTED.md           # Quick start guide
├── LICENSE                      # MIT License
├── requirements.txt             # Dependencies
├── .gitignore                   # Ignored files
├── Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
├── Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
├── docs/
│   ├── ARCHITECTURE.md          # Model architectures
│   ├── SETUP.md                 # Installation guide
│   ├── TROUBLESHOOTING.md       # Common issues
│   └── guides/
│       ├── GIT_SETUP.md         # Git configuration
│       ├── GITHUB_UPLOAD.md     # Upload instructions
│       ├── CONTRIBUTING.md      # Contribution guidelines
│       └── SECURITY.md          # Security policy
└── .github/
    ├── copilot-instructions.md  # AI agent instructions
    ├── workflows/
    │   └── ci.yml               # Automated testing
    └── ISSUE_TEMPLATE/
        ├── bug_report.yml       # Bug report template
        └── feature_request.yml  # Feature request template
```

## Sharing Your Project

Once uploaded, share with:

```
GitHub URL: https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification

Citation:
Tarsoo, S. (2025). PyTorch CIFAR-10 Image Classification. 
Retrieved from https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification
```

## Support

For GitHub-related issues:
- [GitHub Guides](https://guides.github.com/)
- [GitHub Docs](https://docs.github.com/)
- [Git Help](https://git-scm.com/help)

---

**Ready to upload? Follow steps 1-7 above!**

**Last Updated:** December 2025
