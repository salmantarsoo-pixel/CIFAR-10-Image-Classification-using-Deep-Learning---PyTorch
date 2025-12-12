"""CLI wrapper to run training from workspace root.
Usage: python scripts/run_training.py --epochs 10 --batch-size 64
"""
import argparse
from src.cifar10_project import SimpleCNN, get_dataloaders
from src.cifar10_project.train import train


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--epochs", type=int, default=10)
    p.add_argument("--batch-size", type=int, default=64)
    p.add_argument("--lr", type=float, default=0.001)
    p.add_argument("--save", type=str, default=None)
    return p.parse_args()


def main():
    args = parse_args()
    train_loader, test_loader = get_dataloaders(batch_size=args.batch_size)
    model = SimpleCNN()
    train(model, train_loader, test_loader, epochs=args.epochs, lr=args.lr, save_path=args.save)


if __name__ == "__main__":
    main()
