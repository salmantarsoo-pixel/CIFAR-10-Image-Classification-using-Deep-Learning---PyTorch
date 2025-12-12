# Troubleshooting Guide

Solutions to common issues and problems.

---

## Installation Issues

### "Python not found" or "python is not recognized"

**Windows:**
- Install Python from https://python.org
- During installation, check "Add Python to PATH"
- Restart PowerShell/Command Prompt
- Use `python` or `python3`

**macOS/Linux:**
- Install Python 3: `brew install python3`
- Use `python3` instead of `python`

### "pip is not recognized"

**Solution:**
```bash
python -m pip install --upgrade pip
```

### "Could not install packages due to EnvironmentError"

**Solution:**
```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### "No module named 'X'"

**Solution:**
```bash
pip install <missing_package>
# Example:
pip install torch torchvision
```

---

## PyTorch & CUDA Issues

### "No CUDA device available"

This is normal if you don't have a GPU. Code will use CPU instead.

**To install CUDA:**
- https://pytorch.org/get-started/locally/
- Follow platform-specific instructions

### "CUDA out of memory" during training

**Solutions:**

1. **Reduce batch size:**
   ```python
   BATCH_SIZE = 32  # Instead of 64
   ```

2. **Clear GPU cache:**
   ```python
   import torch
   torch.cuda.empty_cache()
   ```

3. **Use CPU:**
   ```python
   DEVICE = torch.device("cpu")
   ```

4. **Restart Jupyter kernel** before running

### "CUDA version mismatch"

**Solution:**
```bash
# Reinstall PyTorch for your CUDA version
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

---

## Jupyter Notebook Issues

### "Jupyter not found"

**Solution:**
```bash
pip install jupyter
jupyter notebook
```

### "Kernel not responding"

**Solution:**
1. Kernel → Restart
2. Or close and reopen notebook
3. If persists: Restart Jupyter entirely

### "Notebooks open but don't run"

**Solutions:**

1. **Check kernel:**
   - Top right: shows Python version
   - Should be "Python 3.8+" or "venv"

2. **Restart kernel:**
   - Kernel → Restart Kernel
   - Run cells again

3. **Check imports:**
   - First cell should import torch
   - If fails, dependencies missing

### "Notebook outputs too large"

**Solution:** Clear outputs
```bash
jupyter nbconvert --to notebook --clear-output --inplace *.ipynb
```

---

## Dataset Issues

### "CIFAR-10 download fails"

**Reason:** Network issue or slow connection  
**Solution:**

1. **Retry:** Run notebook again
2. **Manual download:**
   ```bash
   # Download from: https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz
   # Extract to: ~/.cache/torch/datasets/CIFAR-10/
   ```
3. **Use CPU mode:** May help with timeouts

### "Data files corrupted"

**Solution:** Delete cache and redownload
```python
import shutil
shutil.rmtree('~/.cache/torch/datasets/')

# Then run notebook - will redownload
```

---

## Training Issues

### "Model loss is very high (~2.3) and not decreasing"

**Possible Causes:**
- Normal for random initialization (first epoch)
- Learning rate too low (loss barely decreases)
- Learning rate too high (loss oscillates)

**Solutions:**
```python
LEARNING_RATE = 0.001  # Default (usually good)
# Try: 0.0005 (slower) or 0.002 (faster)
```

### "Training is very slow"

**Check:**
- Using CPU? (Switch to GPU if available)
- Batch size 64? (Smaller = slower, larger = faster)
- Num workers 0? (Simplified, OK for CIFAR-10)

**Speed tips:**
1. Use GPU (10-50x faster)
2. Close other applications
3. Use larger batch size (128 possible)

### "Model accuracy not improving"

**Possible Causes:**
- Wrong device (model on GPU, data on CPU)
- Data not normalized correctly
- Learning rate wrong

**Solutions:**
```python
# Check device
print(f"Model device: {next(model.parameters()).device}")
print(f"Data device: {images.device}")

# Verify normalization
print(f"Image range: [{images.min()}, {images.max()}]")
# Should be [-1, 1]
```

### "GPU memory errors during training"

**Reduce memory usage:**
```python
BATCH_SIZE = 32        # Default 64, reduce
torch.cuda.empty_cache()  # Clear GPU cache

# In training loop
torch.cuda.empty_cache()
```

---

## Visualization Issues

### "Plots not showing"

**In Jupyter:**
```python
%matplotlib inline
```
(Should be in first cell)

**In regular Python:**
```python
import matplotlib.pyplot as plt
plt.show()
```

### "Confusion matrix not displaying"

**Solution:**
```python
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 8))
# Then plot
plt.tight_layout()
plt.show()
```

---

## Git Issues

### "Git not recognized"

**Solution:**
- Install Git: https://git-scm.com/download
- Restart terminal/PowerShell
- Verify: `git --version`

### "fatal: not a git repository"

**Solution:**
```bash
cd /path/to/project
git init
git remote add origin https://github.com/...
```

### "Permission denied (publickey)"

**Solution:**
- Use HTTPS instead of SSH
- Or set up SSH key (see GIT_SETUP.md)
- Or use Personal Access Token

### "Branch 'main' not found"

**Solution:**
```bash
git branch -M main
git push -u origin main
```

---

## File & Path Issues

### "File not found" errors

**Check:**
- Current directory: `pwd` (macOS/Linux) or `cd` (Windows)
- File exists: `ls` (macOS/Linux) or `dir` (Windows)
- Use absolute paths if unsure

**Solution:**
```python
import os
print(os.getcwd())  # Show current directory
```

### "Permission denied" errors

**Windows:** Run as Administrator  
**macOS/Linux:** Use `sudo` or check file permissions

```bash
chmod 755 filename  # Add read/execute permissions
```

---

## Environment Issues

### "Virtual environment not activating"

**Windows:**
```powershell
# In PowerShell, if it fails:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activation:
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### "Wrong Python version active"

**Check:**
```bash
python --version
which python  # Shows path
```

**Solution:**
- Deactivate: `deactivate`
- Reactivate virtual environment: `source venv/bin/activate`

---

## Performance Issues

### "Notebooks running very slowly"

**Check:**
1. GPU being used?
   ```python
   print(torch.cuda.is_available())
   ```

2. CPU usage too high?
   - Check Task Manager (Windows) / Activity Monitor (Mac)
   - Close other applications

3. Disk full?
   - Check disk space
   - Clear cache: `pip cache purge`

### "Memory usage growing"

**Solution:**
```python
# Clear cache periodically
torch.cuda.empty_cache()

# In training loop every N epochs
if (epoch + 1) % 5 == 0:
    torch.cuda.empty_cache()
```

---

## Reproducibility Issues

### "Results different each time"

**Reason:** Random initialization

**Solution:** Set seed
```python
import torch
import numpy as np

SEED = 42
torch.manual_seed(SEED)
np.random.seed(SEED)
```

---

## Quick Checklist

Before asking for help, verify:

- [ ] Python 3.8+ installed
- [ ] Virtual environment active
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Kernel restarted (if Jupyter issue)
- [ ] GPU available (if expecting CUDA)
- [ ] Disk space available
- [ ] Correct file paths used
- [ ] Tried restarting Jupyter/terminal

---

## Getting Help

1. **Check this guide** - Most issues covered
2. **Search error message** - Likely documented
3. **Check Python/PyTorch docs:**
   - https://pytorch.org/docs/
   - https://docs.python.org/3/
4. **GitHub Issues:** https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification

---

*Last Updated: December 2025*
