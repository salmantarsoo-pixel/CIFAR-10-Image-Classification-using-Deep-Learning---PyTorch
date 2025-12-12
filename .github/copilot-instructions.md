# PyTorch CIFAR-10 Image Classification - AI Agent Instructions

## Project Overview
Educational neural networks comparing **Sequential (fully-connected)** vs **CNN architectures** for CIFAR-10 dataset classification. The project contains two Jupyter notebooks implementing complete pipelines from data loading to training, evaluation, and visualization.

## Core Architecture Patterns

### 1. Device Management Pattern
All code uses `.to(device)` for GPU/CPU compatibility:
```python
DEVICE = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
model = CIFAR10SequentialNN(num_classes=10).to(DEVICE)
inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
```
**Key:** Never assume GPU availability; always fall back to CPU gracefully.

### 2. Model Definition Convention
Models inherit from `nn.Module` with explicit `forward()` method:
- Sequential models flatten 3D images (3×32×32=3072) → fully connected layers → 10 outputs
- CNN models use Conv2d layers before flattening
- All models use **no final activation** (CrossEntropyLoss handles softmax)
- Architecture is documented in docstrings explaining input/output shapes

### 3. Data Pipeline Structure
```python
# Fixed components:
- CIFAR-10 normalized: mean=(0.5,0.5,0.5), std=(0.5,0.5,0.5) → [-1,1] range
- Batch size: 64 (training shuffled=True, testing shuffled=False)
- num_workers=0 (no parallel loading in simplified version)
- Training: 50,000 samples, Testing: 10,000 samples
```

### 4. Training Loop Discipline
Essential pattern for all experiments:
1. `model.train()` before each epoch; `model.eval()` for evaluation
2. `optimizer.zero_grad()` before forward pass
3. Track **both loss AND accuracy** (not just loss)
4. **No early stopping** (fixed 10 epochs, simple best-model saving)
5. Evaluate on test set after each complete epoch

## Critical Implementation Details

### Loss & Optimization
- **Loss:** `CrossEntropyLoss()` (expects raw logits, no softmax)
- **Optimizer:** Adam with lr=0.001, no weight decay (L2 regularization omitted)
- **No gradient clipping** in base implementation

### Model Comparison Pattern
Projects compare different architectures by:
1. Defining baseline (simpler) and advanced models as separate classes
2. Counting total/trainable parameters for size comparison
3. Training both independently, tracking separate metrics
4. Visualizing differences (loss gaps, accuracy deltas)

### Evaluation & Visualization
After training, standard outputs include:
- Loss/accuracy curves (detect overfitting via loss gap > 0.5)
- Confusion matrix (10×10 for CIFAR classes)
- Classification report per class (sklearn.metrics)
- Sample predictions with green (✓ correct) / red (✗ incorrect) coding
- Easiest/hardest class analysis

## Key Files & Sections

| Notebook | Purpose | Key Pattern |
|----------|---------|------------|
| `Image Classification with PyTorch - CIFAR-10 Dataset.ipynb` | Sequential NN baseline | Part 1-12: Setup→Model→Training→Visualization |
| `Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb` | Sequential vs CNN comparison | Extends to Parts 13+: Dropout, Batch Norm, CNN architectures |

## Common Tasks

### Adding a New Model Variant
1. Create class inheriting `nn.Module` with same interface as `CIFAR10SequentialNN`
2. Ensure input shape [batch, 3, 32, 32] → output [batch, 10]
3. Use `count_parameters()` to log trainable/total params
4. Train with existing `train_epoch()/evaluate()` functions (reuse pattern)

### Debugging Training Issues
- **High initial loss (~2.3):** Normal for 10-class random initialization
- **Loss gaps > 0.5:** Indicates overfitting; consider dropout/early stopping
- **Accuracy plateauing:** May need different learning rate or architecture
- **Always check:** Device placement, data normalization range [-1,1], batch shapes

### Modifying Hyperparameters
Centralized at start of each notebook:
```python
LEARNING_RATE = 0.001  # Adam's default starting point
NUM_EPOCHS = 10         # Fixed training length
BATCH_SIZE = 64         # Must divide evenly into 50k/10k
```

## Project-Specific Conventions

1. **Seeding:** `torch.manual_seed(42)` + `np.random.seed(42)` for reproducibility
2. **Plotting style:** `sns.set_style("whitegrid")` + figsize=(10,6) or (14,10)
3. **Print formatting:** Uses emoji indicators (✓ success, ⚠️ warning, 🔍 inspection)
4. **Expected outputs:** Included in markdown "Expected Output" cells (guide verification)
5. **No wandb/tensorboard:** Metrics stored in Python lists, plotted with matplotlib

## When Extending This Project

- Keep training loop separate from model definition for reusability
- Always validate forward pass works: `model.eval()` + `with torch.no_grad()`
- Maintain parallel train/test evaluation for overfitting detection
- Document new model architectures with parameter count comparisons
- Use `.state_dict().copy()` for model checkpointing, not pickle

---

**Last Updated:** December 2025 | **Dataset:** CIFAR-10 (10 classes, 32×32 RGB) | **Framework:** PyTorch 2.x
