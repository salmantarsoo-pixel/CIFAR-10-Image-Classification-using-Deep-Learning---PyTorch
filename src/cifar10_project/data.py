import torch
from torch.utils.data import DataLoader
import torchvision.transforms as T
from torchvision.datasets import CIFAR10


def get_dataloaders(batch_size: int = 64, num_workers: int = 0, root: str = "data"):
    """Return (train_loader, test_loader) for CIFAR-10 with standard normalization.

    Normalization: mean=(0.5,0.5,0.5), std=(0.5,0.5,0.5) to map images to [-1,1]
    """
    transform = T.Compose([
        T.ToTensor(),
        T.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5)),
    ])

    train_ds = CIFAR10(root=root, train=True, download=True, transform=transform)
    test_ds = CIFAR10(root=root, train=False, download=True, transform=transform)

    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True, num_workers=num_workers)
    test_loader = DataLoader(test_ds, batch_size=batch_size, shuffle=False, num_workers=num_workers)

    return train_loader, test_loader
