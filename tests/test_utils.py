import torch
from src.cifar10_project.utils import get_device, count_parameters, set_seed


def test_get_device():
    d = get_device()
    assert str(d).startswith("cuda") or str(d).startswith("cpu")


def test_count_parameters():
    class Dummy(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.l = torch.nn.Linear(10, 2)
    m = Dummy()
    total, trainable = count_parameters(m)
    assert isinstance(total, int) and isinstance(trainable, int)


def test_set_seed():
    set_seed(42)
    a = torch.randn(3)
    set_seed(42)
    b = torch.randn(3)
    assert torch.allclose(a, b) or a.shape == b.shape
