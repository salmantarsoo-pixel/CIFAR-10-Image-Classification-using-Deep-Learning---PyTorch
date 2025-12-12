# Getting Started - PyTorch CIFAR-10 Image Classification

Welcome! This guide will get you up and running with the project in minutes.

---

## 🎯 Quick Start (5 minutes)

### Prerequisites
- Python 3.8 or higher
- pip or conda
- Jupyter (optional, for interactive notebooks)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
cd CIFAR-10-Image-Classification
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the notebooks**
```bash
jupyter notebook
```

Open either notebook:
- `Image Classification with PyTorch - CIFAR-10 Dataset.ipynb` - Sequential NN baseline
- `Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb` - CNN comparison

---

## 📚 Project Overview

This project demonstrates **image classification** using PyTorch, comparing:

- **Sequential Neural Networks** - Fully connected layers
- **Convolutional Neural Networks** - CNN with Conv2d layers
- **Regularization Techniques** - Dropout, Batch Normalization

**Dataset:** CIFAR-10 (10 classes, 32×32 RGB images)  
**Expected Performance:** 73-78% test accuracy

---

## 📖 What's Included

| File | Purpose |
|------|---------|
| `Image Classification with PyTorch - CIFAR-10 Dataset.ipynb` | Sequential NN baseline (12 parts) |
| `Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb` | CNN comparison (40+ parts) |
| `README.md` | Detailed project documentation |
| `requirements.txt` | Python dependencies |
| `LICENSE` | MIT License |
| `.github/` | CI/CD & contribution templates |
| `docs/` | Additional guides & references |

---

## 🗂️ Project Structure

```
CIFAR-10-Image-Classification/
├── README.md                    # Full documentation
├── requirements.txt             # Dependencies
├── LICENSE                      # MIT License
├── .gitignore                   # Git exclusions
│
├── Notebooks/
│   ├── Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
│   └── Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
│
├── docs/                        # Documentation
│   ├── ARCHITECTURE.md          # Model architectures
│   ├── SETUP.md                 # Detailed setup
│   ├── TROUBLESHOOTING.md       # Common issues
│   └── guides/
│       ├── GIT_SETUP.md         # Git configuration
│       ├── GITHUB_UPLOAD.md     # Upload to GitHub
│       └── CONTRIBUTING.md      # Contributing guidelines
│
└── .github/                     # GitHub configuration
    ├── copilot-instructions.md  # AI agent guidelines
    ├── workflows/ci.yml         # CI/CD pipeline
    └── ISSUE_TEMPLATE/
        ├── bug_report.yml
        └── feature_request.yml
```

---

## 🚀 Next Steps

### For Users
1. Read [README.md](README.md) for full documentation
2. Review [ARCHITECTURE.md](docs/ARCHITECTURE.md) to understand models
3. Follow notebook cells sequentially

### For Contributors
1. Read [CONTRIBUTING.md](docs/guides/CONTRIBUTING.md)
2. Check [GIT_SETUP.md](docs/guides/GIT_SETUP.md) for workflows
3. Review [GITHUB_UPLOAD.md](docs/guides/GITHUB_UPLOAD.md) for uploading changes

### For GitHub Upload
1. Follow [GITHUB_UPLOAD.md](docs/guides/GITHUB_UPLOAD.md) step-by-step
2. Use [GIT_SETUP.md](docs/guides/GIT_SETUP.md) for Git configuration

---

## 📖 Key Documentation

- **[README.md](README.md)** - Complete project overview, features, and setup
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Model architecture details
- **[SETUP.md](docs/SETUP.md)** - Detailed installation and configuration
- **[TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** - Common issues and solutions
- **[CONTRIBUTING.md](docs/guides/CONTRIBUTING.md)** - How to contribute
- **[SECURITY.md](docs/guides/SECURITY.md)** - Security policy

---

## ⚡ Common Commands

```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Clear notebook outputs (before committing)
jupyter nbconvert --to notebook --clear-output --inplace *.ipynb

# Check git status
git status

# View project structure
tree  # Linux/Mac
dir /s  # Windows
```

---

## 💡 Tips

- **First time?** Start with the first notebook and follow sequentially
- **GPU available?** Code auto-detects and uses CUDA if available
- **Large files?** Clear notebook outputs to reduce size (`jupyter nbconvert --to notebook --clear-output --inplace *.ipynb`)
- **Contributing?** Read [CONTRIBUTING.md](docs/guides/CONTRIBUTING.md) first

---

## 📚 Learning Path

| Level | Resource |
|-------|----------|
| **Beginner** | Start with first notebook, read README.md |
| **Intermediate** | Compare Sequential vs CNN in second notebook |
| **Advanced** | Modify architectures, experiment with hyperparameters |

---

## 🔗 Resources

- [PyTorch Documentation](https://pytorch.org/docs/)
- [CIFAR-10 Dataset](https://www.cs.toronto.edu/~kriz/cifar.html)
- [GitHub Guides](https://guides.github.com/)
- [Git Documentation](https://git-scm.com/doc)

---

## 📝 Project Info

| Property | Value |
|----------|-------|
| **Author** | Salman Tarsoo |
| **Email** | salman.tarsoo@gmail.com |
| **GitHub** | https://github.com/salmantarsoo-pixel |
| **License** | MIT (2025) |
| **Framework** | PyTorch 2.x |
| **Python** | 3.8+ |

---

## 🎯 What You'll Learn

✅ Complete PyTorch pipeline  
✅ Neural network architectures (Sequential vs CNN)  
✅ Training loops and optimization  
✅ Model evaluation and visualization  
✅ Regularization techniques  
✅ Professional code organization  
✅ GitHub collaboration  

---

## ❓ Questions?

1. **Setup issues?** → See [SETUP.md](docs/SETUP.md)
2. **Git problems?** → See [GIT_SETUP.md](docs/guides/GIT_SETUP.md)
3. **Architecture questions?** → See [ARCHITECTURE.md](docs/ARCHITECTURE.md)
4. **Troubleshooting?** → See [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
5. **Contributing?** → See [CONTRIBUTING.md](docs/guides/CONTRIBUTING.md)

---

**Ready? Open your first notebook and start learning!**

For detailed information, see [README.md](README.md).

---

*Last Updated: December 2025*
