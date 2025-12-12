import torch
from src.cifar10_project.models import CIFAR10SequentialNN, SimpleCNN


def test_sequential_forward():
    model = CIFAR10SequentialNN()
    x = torch.randn(2, 3, 32, 32)
    y = model(x)
    assert y.shape == (2, 10)


def test_cnn_forward():
    model = SimpleCNN()
    x = torch.randn(4, 3, 32, 32)
    y = model(x)
    assert y.shape == (4, 10)
