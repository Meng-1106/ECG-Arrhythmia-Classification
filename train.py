"""Main training script."""

from __future__ import annotations

import argparse
from pathlib import Path

import torch
import torch.nn as nn
from tqdm import tqdm

from dataset import build_dataloaders
from model import build_model
from utils import EarlyStopping, get_device, load_config, set_seed


def train_one_epoch(
    model: nn.Module,
    loader,
    criterion,
    optimizer,
    device: torch.device,
) -> tuple[float, float]:
    model.train()
    total_loss = 0.0
    correct = 0
    total = 0

    for x, y in loader:
        x, y = x.to(device), y.to(device)
        optimizer.zero_grad()
        out = model(x)
        loss = criterion(out, y)
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * y.size(0)
        pred = out.argmax(dim=1)
        correct += (pred == y).sum().item()
        total += y.size(0)

    return total_loss / total, correct / total


@torch.no_grad()
def evaluate(
    model: nn.Module,
    loader,
    criterion,
    device: torch.device,
) -> tuple[float, float]:
    model.eval()
    total_loss = 0.0
    correct = 0
    total = 0

    for x, y in loader:
        x, y = x.to(device), y.to(device)
        out = model(x)
        loss = criterion(out, y)
        total_loss += loss.item() * y.size(0)
        pred = out.argmax(dim=1)
        correct += (pred == y).sum().item()
        total += y.size(0)

    return total_loss / total, correct / total


def main() -> None:
    parser = argparse.ArgumentParser(description="Train ECG arrhythmia classifier")
    parser.add_argument("--config", type=str, default="config.yaml")
    parser.add_argument("--model", type=str, default=None, help="Override model: cnn|lstm")
    parser.add_argument("--dataset", type=str, default=None, help="Override dataset: dummy|cinc2017")
    parser.add_argument("--epochs", type=int, default=None)
    parser.add_argument("--kernel_size", type=int, default=None)
    parser.add_argument("--lr", type=float, default=None)
    parser.add_argument("--conv_channels", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--reduction", type=int, default=None)
    parser.add_argument("--wandb", action="store_true", help="Enable WandB logging")
    args = parser.parse_args()

    config = load_config(args.config)
    if args.model:
        config["model"]["name"] = args.model
    if args.dataset:
        config["data"]["dataset"] = args.dataset
    if args.epochs:
        config["training"]["epochs"] = args.epochs
    if args.kernel_size is not None:
        config["model"]["kernel_size"] = args.kernel_size
    if args.lr is not None:
        config["training"]["lr"] = args.lr
    if args.conv_channels is not None:
        config["model"]["conv_channels"] = args.conv_channels 
    if args.seed is not None:
        config["data"]["seed"] = args.seed
    if args.reduction is not None:
        config["model"]["reduction"] = args.reduction
    if args.wandb:
        config["training"]["wandb"] = True

    set_seed(config["data"]["seed"])
    device = get_device(config["training"].get("device", "auto"))
    print(f"Device: {device}")

    train_loader, val_loader, source = build_dataloaders(config)
    print(f"Data source: {source}")
    print(f"Train batches: {len(train_loader)}, Val batches: {len(val_loader)}")

    model = build_model(config).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=config["training"]["lr"])
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", factor=0.5, patience=3
    )
    early_stopping = EarlyStopping(patience=7)

    use_wandb = config["training"].get("wandb", False)
    if use_wandb:
        import wandb

        wandb.init(
            project=config["training"]["wandb_project"],
            name=config["training"].get("run_name"),
            config=config,
        )

    checkpoint_dir = Path("checkpoints")
    checkpoint_dir.mkdir(exist_ok=True)
    best_val_acc = 0.0
    best_path = checkpoint_dir / "best_model.pt"

    epochs = config["training"]["epochs"]
    for epoch in range(1, epochs + 1):
        train_loss, train_acc = train_one_epoch(
            model, train_loader, criterion, optimizer, device
        )
        val_loss, val_acc = evaluate(model, val_loader, criterion, device)
        scheduler.step(val_loss)

        print(
            f"Epoch {epoch:02d}/{epochs} | "
            f"train_loss={train_loss:.4f} train_acc={train_acc:.4f} | "
            f"val_loss={val_loss:.4f} val_acc={val_acc:.4f}"
        )

        if use_wandb:
            wandb.log(
                {
                    "train_loss": train_loss,
                    "train_acc": train_acc,
                    "val_loss": val_loss,
                    "val_acc": val_acc,
                    "lr": optimizer.param_groups[0]["lr"],
                    "epoch": epoch,
                }
            )

        if val_acc > best_val_acc:
            best_val_acc = val_acc
            torch.save(model.state_dict(), best_path)
            print(f"  -> Saved best checkpoint (val_acc={best_val_acc:.4f})")

        if early_stopping(val_loss):
            print(f"Early stopping at epoch {epoch}")
            break

    print(f"\nTraining done. Best val_acc={best_val_acc:.4f}")
    print(f"Best model saved to {best_path}")

    if use_wandb:
        import wandb

        wandb.finish()


if __name__ == "__main__":
    main()
