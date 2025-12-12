# Project Architecture & Models

## Overview

This project compares three neural network architectures for CIFAR-10 classification:
1. Baseline Sequential NN
2. Advanced Sequential NN
3. Convolutional Neural Networks (CNN)

---

## Model Architectures

### 1. Baseline Sequential NN

**Purpose:** Simple baseline for comparison

```
Input (3×32×32) 
  ↓
Flatten (3,072 features)
  ↓
Dense(128) + ReLU
  ↓
Dense(10) [logits]
```

**Parameters:** 393,866  
**Expected Accuracy:** ~65%  
**Training Time:** 2-3 minutes  

---

### 2. CIFAR-10 Sequential NN

**Purpose:** More complex sequential model

```
Input (3×32×32)
  ↓
Flatten (3,072 features)
  ↓
Dense(512) + ReLU
  ↓
Dense(256) + ReLU
  ↓
Dense(128) + ReLU
  ↓
Dense(10) [logits]
```

**Parameters:** 1,716,490  
**Expected Accuracy:** ~73%  
**Training Time:** 3-4 minutes  
**4.4x more parameters than baseline**

---

### 3. CNN with Regularization

**Purpose:** Leverage spatial features with regularization

```
Input (3×32×32)
  ↓
Conv2d(3→32, 3×3) + ReLU + MaxPool(2×2)
  ↓
Conv2d(32→64, 3×3) + ReLU + MaxPool(2×2)
  ↓
Flatten
  ↓
Dense(128) + ReLU
  ↓
Dense(10) [logits]
```

**Variants:**
- With Dropout (Drop 20%)
- With Batch Normalization
- Combined (Dropout + BatchNorm)

**Parameters:** 500K-600K  
**Expected Accuracy:** 76-79%  
**Training Time:** 4-6 minutes  

---

## Key Architecture Decisions

### No Final Activation
- Models output **raw logits**
- `CrossEntropyLoss` handles softmax internally
- Numerically more stable

### Batch Size: 64
- Divides evenly into CIFAR-10 splits
- Good balance between gradient quality and speed
- Training: 782 batches
- Testing: 157 batches

### Normalization: [-1, 1]
- Mean: (0.5, 0.5, 0.5)
- Std: (0.5, 0.5, 0.5)
- Faster convergence than [0, 1]

### Optimizer: Adam
- Learning Rate: 0.001
- No L2 regularization (weight decay)
- Adaptive learning rates for each parameter

### Loss Function: CrossEntropyLoss
- Combines LogSoftmax + NLLLoss
- Perfect for multi-class (10 classes)
- Expects raw logits (no softmax)

---

## Training Details

### Hyperparameters
```python
BATCH_SIZE = 64
NUM_EPOCHS = 10
LEARNING_RATE = 0.001
SEED = 42 (reproducibility)
```

### Device Management
- Auto-detects GPU (CUDA)
- Falls back to CPU
- All tensors moved to device with `.to(device)`

### Training Loop Pattern
```python
1. model.train()
2. optimizer.zero_grad()
3. Forward pass
4. Calculate loss
5. Backward pass
6. optimizer.step()
```

### Evaluation
```python
1. model.eval()
2. with torch.no_grad():
     Calculate test metrics
3. Track loss & accuracy
```

---

## Performance Comparison

| Model | Parameters | Test Acc | Training Time |
|-------|-----------|----------|--------------|
| Baseline | 394K | ~65% | 2-3 min |
| Sequential | 1.7M | ~73% | 3-4 min |
| CNN (Dropout) | 500K | ~76% | 4-5 min |
| CNN (BatchNorm) | 550K | ~78% | 5-6 min |
| CNN (Both) | 600K | ~79% | 6-7 min |

*Times approximate; depends on GPU availability*

---

## Regularization Techniques

### Dropout
- Randomly drops neurons during training
- Prevents overfitting
- Disabled during evaluation (`model.eval()`)
- Rate: 20% (0.2)

### Batch Normalization
- Normalizes layer inputs
- Reduces internal covariate shift
- Speeds up training
- Different behavior in train vs eval modes

### Combined Approach
- Dropout after activation
- BatchNorm after linear/conv
- Most effective regularization

---

## Overfitting Detection

**Check loss curves:**
- Training loss ↓ (decreasing)
- Test loss ↓ then ↑ (overfitting if ↑)

**Loss gap analysis:**
- Gap = Test Loss - Train Loss
- Gap < 0.3: Good (no overfitting)
- Gap 0.3-0.5: Acceptable
- Gap > 0.5: Overfitting (consider dropout)

---

## Model Visualization

### Confusion Matrix
- 10×10 grid (10 CIFAR-10 classes)
- Diagonal: correct predictions
- Off-diagonal: misclassifications
- Identifies difficult class pairs

### Loss Curves
- Training loss (steady decrease)
- Test loss (should follow training loss)
- Shows convergence and stability

### Accuracy Curves
- Shows learning progress
- Test accuracy improvement over epochs
- Marks best epoch

---

## Input/Output Shapes

```python
# Input shape: [batch_size, channels, height, width]
Input:  torch.Size([64, 3, 32, 32])

# Flattened: [batch_size, features]
Flattened: torch.Size([64, 3072])

# Output shape: [batch_size, num_classes]
Output: torch.Size([64, 10])

# Predictions: [batch_size]
Predictions: torch.Size([64])
```

---

## Memory Considerations

### GPU Memory
- Batch size 64: ~500MB per batch
- Model weights: Sequential ~7MB, CNN ~3MB
- Activations: Scales with batch size

### CPU Memory
- Similar but no GPU acceleration
- Slower training (10-50x slower)

### Reducing Memory
- Reduce batch size to 32
- Use smaller models
- Enable gradient checkpointing (advanced)

---

## Extending the Models

### Add More Layers
```python
# Sequential
nn.Linear(256, 128),
nn.ReLU(),
nn.Linear(128, 64),
nn.ReLU(),
# ... more layers ...
nn.Linear(64, 10),
```

### Adjust Dropout Rate
```python
nn.Dropout(0.3)  # 30% instead of 20%
```

### Different Activation
```python
nn.ReLU()      # Current
nn.LeakyReLU() # Alternative
nn.ELU()       # Another option
```

---

## Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| High loss (~2.3) | Random initialization | Normal, improves with training |
| Loss not decreasing | Bad learning rate | Try 0.0005 or 0.002 |
| Loss oscillates | Learning rate too high | Reduce by half |
| Overfitting | Too large model | Add dropout or reduce size |
| GPU out of memory | Batch size too large | Reduce to 32 or 16 |

---

## References

- [PyTorch Documentation](https://pytorch.org/docs/)
- [CIFAR-10 Paper](https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf)
- [Understanding Dropout](http://www.jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf)
- [Batch Normalization](https://arxiv.org/abs/1502.03167)

---

*Last Updated: December 2025*
