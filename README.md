# PyTorch CIFAR-10 Image Classification

A comprehensive educational project comparing **Sequential Neural Networks** and **Convolutional Neural Networks (CNNs)** for image classification on the CIFAR-10 dataset using PyTorch.

## 📋 Project Overview

This project demonstrates a complete machine learning pipeline including:
- Data loading and preprocessing (CIFAR-10: 32×32 RGB images, 10 classes)
- Multiple neural network architectures (Sequential, Baseline, CNN variants)
- Training loops with loss and accuracy tracking
- Model evaluation and visualization
- Regularization techniques (Dropout, Batch Normalization)

## 🎯 Key Features

- **Two Main Notebooks:**
  - `Image Classification with PyTorch - CIFAR-10 Dataset.ipynb` - Sequential NN baseline
  - `Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb` - Architecture comparison

- **Architecture Variants:**
  - Baseline Sequential NN (1 hidden layer, ~394K parameters)
  - CIFAR10 Sequential NN (3 hidden layers, ~1.7M parameters)
  - CNN models with regularization (Dropout, Batch Norm)

- **Model Improvements:**
  - Dropout regularization to prevent overfitting
  - Batch normalization for faster convergence
  - Comparative analysis of parameter efficiency

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- pip or conda

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
cd CIFAR-10-Image-Classification
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## 📚 Notebooks Overview

### Notebook 1: Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
**Purpose:** Sequential NN baseline implementation

**Parts:**
1. Imports and environment setup
2. Device configuration (GPU/CPU detection)
3. Data transforms and normalization
4. CIFAR-10 dataset loading
5. DataLoader creation
6. Sequential NN model definition
7. Baseline model for comparison
8. Model instantiation and parameter counting
9. Loss function (CrossEntropyLoss) and Adam optimizer
10. Training loop with metrics tracking
11. Training execution (10 epochs)
12. Results visualization (loss curves, accuracy, confusion matrix)

**Expected Performance:** ~73% test accuracy after 10 epochs

### Notebook 2: Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
**Purpose:** Extended comparison with CNN and regularization techniques

**Additional Parts (13+):**
- Improvement 1: Dropout Regularization
- Improvement 2: Batch Normalization
- Improvement 3: CNN Architecture
- CNN Model with Conv2d layers
- Comparative analysis of all architectures
- Detailed performance metrics and visualizations

## 🚀 Quick Start

1. **Open the notebooks in Jupyter:**
```bash
jupyter notebook
```

2. **Run cells sequentially** (each notebook is self-contained and includes expected outputs)

3. **Expected outputs:**
   - Training progress with batch-wise accuracy
   - Loss and accuracy curves
   - Confusion matrix showing per-class performance
   - Sample predictions with correct/incorrect indicators
   - Classification report with precision, recall, F1-score

## 📊 Key Architecture Details

### Sequential Network
```python
Input (3×32×32) 
  → Flatten (3072 features)
  → FC(3072→512) + ReLU
  → FC(512→256) + ReLU
  → FC(256→128) + ReLU
  → FC(128→10) [logits]
```

### Baseline Network
```python
Input (3×32×32)
  → Flatten (3072 features)
  → FC(3072→128) + ReLU
  → FC(128→10) [logits]
```

### CNN Network
```python
Input (3×32×32)
  → Conv2d(3→32) + ReLU + MaxPool
  → Conv2d(32→64) + ReLU + MaxPool
  → Flatten
  → FC(64*8*8→128) + ReLU
  → FC(128→10) [logits]
```

## 🔧 Configuration

All hyperparameters are centralized at the start of each notebook:

```python
BATCH_SIZE = 64           # Training/test batch size
NUM_EPOCHS = 10           # Fixed training epochs
LEARNING_RATE = 0.001     # Adam optimizer learning rate
SEED = 42                 # Reproducibility
```

### Data Normalization
- **Mean:** (0.5, 0.5, 0.5)
- **Std Dev:** (0.5, 0.5, 0.5)
- **Pixel Range:** [-1, 1]

### Training Details
- **Optimizer:** Adam (no L2 regularization)
- **Loss Function:** CrossEntropyLoss
- **Train/Test Split:** 50,000 / 10,000 samples
- **Device:** Automatic GPU/CPU detection

## 📈 Expected Results

| Model | Parameters | Test Accuracy | Training Time |
|-------|-----------|---------------|---------------|
| Baseline Sequential | 394K | ~65% | ~2-3 min |
| CIFAR10 Sequential | 1.7M | ~73% | ~3-4 min |
| CNN (Dropout) | 500K | ~76% | ~4-5 min |
| CNN (BatchNorm) | 550K | ~78% | ~5-6 min |

*Times approximate; depends on GPU availability and batch processing speed*

## 🐛 Debugging Tips

### High Initial Loss (~2.3)
- **Normal behavior** for random initialization with 10 classes
- Loss ≈ -ln(0.1) for uniform random predictions

### Loss Gaps > 0.5
- Indicates overfitting
- Consider increasing dropout rate or reducing model size
- Early stopping can help (not implemented in base version)

### Accuracy Plateauing
- Try different learning rate (0.0005 or 0.002)
- Increase model capacity or architecture depth
- Add data augmentation

### GPU Out of Memory
- Reduce batch size to 32
- Use CPU mode (automatically falls back)
- Reduce model layer sizes

## 📚 Key Concepts

### Device Management Pattern
```python
DEVICE = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
model = model.to(DEVICE)
inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
```

### Training Loop Pattern
```python
model.train()                    # Enable training mode
optimizer.zero_grad()            # Clear old gradients
outputs = model(inputs)          # Forward pass
loss = criterion(outputs, targets)  # Calculate loss
loss.backward()                  # Backward pass
optimizer.step()                 # Update parameters
```

### Evaluation Pattern
```python
model.eval()                     # Disable dropout/batch norm
with torch.no_grad():            # No gradient calculation
    outputs = model(inputs)
    loss = criterion(outputs, targets)
```

## 📋 Project Structure

```
CIFAR-10-Image-Classification/
├── README.md                    # Project overview
├── GETTING_STARTED.md           # Quick start guide
├── .gitignore                   # Git exclusions
├── requirements.txt             # Dependencies
├── LICENSE                      # MIT License
├── .github/                     # GitHub configuration
│   ├── copilot-instructions.md  # AI agent guidelines
│   ├── workflows/ci.yml         # CI/CD pipeline
│   └── ISSUE_TEMPLATE/          # Issue templates
├── docs/                        # Documentation
│   ├── ARCHITECTURE.md          # Model architectures
│   ├── SETUP.md                 # Installation guide
│   ├── TROUBLESHOOTING.md       # Common issues
│   └── guides/
│       ├── GIT_SETUP.md         # Git configuration
│       ├── GITHUB_UPLOAD.md     # GitHub upload guide
│       ├── CONTRIBUTING.md      # Contributing guidelines
│       └── SECURITY.md          # Security policy
├── Image Classification with PyTorch - CIFAR-10 Dataset.ipynb
└── Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb
```

## 🔗 Dependencies

See `requirements.txt` for complete list:
- **torch**: Deep learning framework
- **torchvision**: Computer vision utilities
- **numpy**: Numerical computing
- **matplotlib**: Visualization
- **seaborn**: Statistical visualization
- **scikit-learn**: Machine learning utilities

## 💡 Use Cases

- **Learning:** Understanding neural network architectures and training
- **Comparison:** Evaluating Sequential vs CNN performance
- **Experimentation:** Testing regularization techniques
- **Reference:** Template for other image classification projects

## 🤝 Contributing

This is an educational project. We welcome contributions! Please see [CONTRIBUTING.md](docs/guides/CONTRIBUTING.md) for guidelines on:
- Reporting bugs
- Suggesting enhancements
- Submitting pull requests
- Code style guidelines

## 📚 Documentation

Complete documentation is available in the `docs/` folder:
- [Getting Started](GETTING_STARTED.md) - Quick start guide
- [Architecture](docs/ARCHITECTURE.md) - Detailed model architectures
- [Setup Guide](docs/SETUP.md) - Installation and configuration
- [Troubleshooting](docs/TROUBLESHOOTING.md) - Solutions to common issues
- [Git Setup](docs/guides/GIT_SETUP.md) - Version control configuration
- [GitHub Upload](docs/guides/GITHUB_UPLOAD.md) - Steps to upload to GitHub
- [Security Policy](docs/guides/SECURITY.md) - Security guidelines

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## ✍️ Author

**Salman Tarsoo**
- GitHub: [@salmantarsoo-pixel](https://github.com/salmantarsoo-pixel)
- Email: salman.tarsoo@gmail.com

## 🙏 Acknowledgments

- CIFAR-10 dataset creators
- PyTorch documentation and community
- Educational resources on deep learning

## 📞 Support

For questions or issues:
1. Check the notebooks' "Expected Output" sections
2. Review the debugging tips section
3. Open an issue on GitHub

---

**Last Updated:** December 2025
**PyTorch Version:** 2.x
**Dataset:** CIFAR-10
**License:** MIT
