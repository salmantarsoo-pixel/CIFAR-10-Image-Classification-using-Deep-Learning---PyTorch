# Contributing to CIFAR-10 Image Classification

Thank you for your interest in contributing! This project welcomes contributions from anyone interested in machine learning and neural networks.

## How to Contribute

### Reporting Bugs
- Check existing issues first
- Provide a clear, descriptive title
- Include steps to reproduce the problem
- Specify your environment (Python version, PyTorch version, OS)
- Include error messages and relevant code snippets

### Suggesting Enhancements
- Use a clear, descriptive title
- Provide a detailed description of the enhancement
- Explain why it would be useful
- Include examples of how it would work

### Submitting Pull Requests

1. **Fork the repository** and create your branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes:**
   - Follow the existing code style
   - Keep notebooks well-documented
   - Add clear comments for complex logic
   - Test your changes thoroughly

3. **Commit with meaningful messages:**
   ```bash
   git commit -m "Add feature: clear description of changes"
   ```

4. **Push to your fork:**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open a Pull Request:**
   - Provide a clear description of changes
   - Reference any related issues
   - Explain why the change is needed
   - Include before/after results if applicable

## Code Style Guidelines

- **Python:** Follow PEP 8 conventions
- **Comments:** Use clear, concise comments explaining complex logic
- **Variables:** Use descriptive names (avoid single letters except in loops)
- **Functions:** Include docstrings explaining purpose, inputs, and outputs

### Example Function Format
```python
def count_parameters(model):
    """Count total and trainable parameters in a model.
    
    Args:
        model: PyTorch nn.Module instance
        
    Returns:
        tuple: (total_parameters, trainable_parameters)
    """
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return total_params, trainable_params
```

## Notebook Guidelines

When modifying notebooks:
- Keep cells focused on a single concept
- Include markdown explanations above code cells
- Add "Expected Output" cells showing example results
- Use print statements with emojis for clarity (✓, ⚠️, 🔍, 📊, etc.)
- Document hyperparameter choices

## Testing Checklist

Before submitting, verify:
- [ ] Code runs without errors
- [ ] Output matches expected results
- [ ] Comments and docstrings are clear
- [ ] No unnecessary files are included
- [ ] Notebook outputs are cleared (if modifying notebooks)

## Areas for Contribution

- Architecture improvements (new model variants)
- Performance optimizations
- Documentation enhancements
- Bug fixes
- Additional visualizations
- Data augmentation techniques
- Regularization improvements
- Hardware acceleration methods

## Questions?

- Check existing issues and discussions
- Review the README.md and copilot-instructions.md
- Open a new issue with your question

---

Thank you for contributing to this educational project!
