# Setup & Installation

Complete setup instructions for the project.

---

## System Requirements

- **Python:** 3.8 or higher
- **OS:** Windows, macOS, or Linux
- **RAM:** 4GB minimum (8GB recommended)
- **GPU:** Optional (CUDA 11.8+)
- **Disk Space:** 500MB for dependencies + 1GB for CIFAR-10 dataset

---

## Installation Steps

### 1. Clone Repository

```bash
git clone https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
cd CIFAR-10-Image-Classification
```

### 2. Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import torchvision; print(f'Torchvision: {torchvision.__version__}')"
```

---

## GPU Setup (Optional)

### Check GPU Availability

```python
import torch
print(torch.cuda.is_available())
print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU Only")
```

### Install CUDA (if not present)

Visit: https://pytorch.org/get-started/locally/

Select:
- PyTorch Build: Stable
- Your OS: Windows/Mac/Linux
- Language: Python
- Compute Platform: CUDA 11.8

Copy the install command and run it.

### Verify CUDA

```bash
# Check NVIDIA CUDA
nvcc --version

# Check cuDNN
python -c "import torch; print(torch.backends.cudnn.version())"
```

---

## Running Notebooks

### Option 1: Jupyter Lab (Recommended)

```bash
jupyter lab
```

Then navigate to notebooks and open them.

### Option 2: Jupyter Notebook

```bash
jupyter notebook
```

### Option 3: VS Code

1. Open VS Code
2. Install "Jupyter" extension
3. Open `.ipynb` file
4. Select Python kernel
5. Run cells

### Option 4: PyCharm

1. Open PyCharm
2. Open `.ipynb` file
3. Run cells directly

---

## Project Structure

```
CIFAR-10-Image-Classification/
├── GETTING_STARTED.md              # This file entry point
├── README.md                        # Full documentation
├── requirements.txt                 # Dependencies
├── LICENSE                          # MIT License
├── .gitignore                       # Git exclusions
│
├── Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
├── Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
│
├── docs/                            # Documentation
│   ├── ARCHITECTURE.md              # Model details
│   ├── SETUP.md                     # This file
│   ├── TROUBLESHOOTING.md           # Common issues
│   └── guides/
│       ├── GIT_SETUP.md
│       ├── GITHUB_UPLOAD.md
│       └── CONTRIBUTING.md
│
└── .github/                         # GitHub config
    ├── copilot-instructions.md
    ├── workflows/ci.yml
    └── ISSUE_TEMPLATE/
```

---

## Dependencies Explained

| Package | Version | Purpose |
|---------|---------|---------|
| torch | ≥2.0.0 | Deep learning framework |
| torchvision | ≥0.15.0 | Computer vision utilities |
| numpy | ≥1.21.0 | Numerical computing |
| matplotlib | ≥3.5.0 | Plotting & visualization |
| seaborn | ≥0.12.0 | Statistical graphics |
| scikit-learn | ≥1.0.0 | ML metrics & utilities |
| jupyter | ≥1.0.0 | Interactive notebooks |
| ipykernel | ≥6.0.0 | Jupyter kernel |

---

## Troubleshooting

### Import Error: "No module named 'torch'"

**Solution:**
```bash
pip install torch torchvision
```

### CUDA Error: "CUDA out of memory"

**Solution 1:** Reduce batch size in notebooks
```python
BATCH_SIZE = 32  # Instead of 64
```

**Solution 2:** Use CPU
```python
DEVICE = torch.device("cpu")  # Force CPU
```

### Jupyter Not Found

**Solution:**
```bash
pip install jupyter
jupyter notebook
```

### Dataset Download Fails

**Solution:** Manual download
```python
# CIFAR-10 auto-downloads on first run
# If network fails, manually download from:
# https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz
```

---

## Jupyter Tips

### Clear Notebook Outputs

```bash
jupyter nbconvert --to notebook --clear-output --inplace *.ipynb
```

### Update Kernel

```bash
python -m ipykernel install --user --name venv --display-name "Python (venv)"
```

### Restart Kernel

In Jupyter: Kernel → Restart Kernel

---

## Environment Variables

### Set Python Path

**Windows:**
```powershell
$env:PYTHONPATH = "$env:PYTHONPATH;C:\path\to\project"
```

**macOS/Linux:**
```bash
export PYTHONPATH="${PYTHONPATH}:/path/to/project"
```

---

## Performance Tips

1. **Use GPU** - 10-50x faster than CPU
2. **Close other applications** - More RAM available
3. **Clear notebook outputs** - Smaller file sizes
4. **Use batch processing** - More efficient than single samples
5. **Monitor memory** - Watch task manager/Activity Monitor

---

## Uninstall / Clean Up

### Deactivate Virtual Environment

```bash
deactivate
```

### Remove Virtual Environment

**Windows:**
```powershell
rmdir venv /s
```

**macOS/Linux:**
```bash
rm -rf venv
```

### Clear PyTorch Cache

```python
import torch
torch.cuda.empty_cache()
```

---

## Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed successfully
- [ ] PyTorch imports without error
- [ ] GPU detected (if available)
- [ ] Jupyter works
- [ ] Notebooks open correctly

---

## Next Steps

1. **Run GETTING_STARTED.md** quick start
2. **Open first notebook** in Jupyter
3. **Follow notebook cells** sequentially
4. **Review ARCHITECTURE.md** for details
5. **Experiment** with hyperparameters

---

## Support

- **Setup Issues:** See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Architecture Questions:** See [ARCHITECTURE.md](ARCHITECTURE.md)
- **Contributing:** See [guides/CONTRIBUTING.md](guides/CONTRIBUTING.md)

---

*Last Updated: December 2025*
