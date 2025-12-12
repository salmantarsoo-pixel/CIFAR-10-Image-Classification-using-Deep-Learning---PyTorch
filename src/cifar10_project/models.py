import torch
import torch.nn as nn

class CIFAR10SequentialNN(nn.Module):
    """Simple fully-connected network for CIFAR-10.

    Input: [batch, 3, 32, 32] -> flattened to 3072
    Output: [batch, 10]
    """
    def __init__(self, num_classes: int = 10):
        super().__init__()
        self.flatten = nn.Flatten()
        self.net = nn.Sequential(
            nn.Linear(3 * 32 * 32, 512),
            nn.ReLU(inplace=True),
            nn.Linear(512, 256),
            nn.ReLU(inplace=True),
            nn.Linear(256, 128),
            nn.ReLU(inplace=True),
            nn.Linear(128, num_classes),
        )

    def forward(self, x):
        x = self.flatten(x)
        return self.net(x)


class SimpleCNN(nn.Module):
    """Small CNN for CIFAR-10 classification.

    Architecture:
      Conv(3->32) -> ReLU -> Conv(32->64) -> ReLU -> MaxPool -> Flatten -> FC
    """
    def __init__(self, num_classes: int = 10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 16 * 16, 256),
            nn.ReLU(inplace=True),
            nn.Linear(256, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x
