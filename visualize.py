"""Visualization script for ECG classification models.

Usage:
    python visualize.py --config config.yaml --checkpoint checkpoints/best_model.pt

Generates:
    - Normalized confusion matrix (saved to PDF)
    - Per-class metrics table (printed to console)
    - Correct and misclassified waveform plots (saved to PDF)
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt
import matplotlib

from dataset import CINC2017_LABEL_NAMES, build_dataloaders
from model import build_model
from utils import get_device, load_config

# Use a non-interactive backend so it works headless
matplotlib.use("Agg")


@torch.no_grad()
def collect_predictions(
    model: nn.Module,
    loader: DataLoader,
    device: torch.device,
) -> tuple[list[np.ndarray], np.ndarray, np.ndarray]:
    """Collect all predictions, labels, and raw signals from a DataLoader."""
    model.eval()
    all_signals: list[np.ndarray] = []
    all_labels: list[int] = []
    all_preds: list[int] = []

    for x, y in loader:
        x, y = x.to(device), y.to(device)
        out = model(x)
        preds = out.argmax(dim=1)

        for i in range(x.size(0)):
            all_signals.append(x[i, 0].cpu().numpy())

        all_labels.extend(y.cpu().numpy().tolist())
        all_preds.extend(preds.cpu().numpy().tolist())

    return all_signals, np.array(all_labels), np.array(all_preds)


def plot_confusion_matrix(
    all_labels: np.ndarray,
    all_preds: np.ndarray,
    class_names: list[str],
    save_path: Path,
) -> None:
    """Plot and save a normalized confusion matrix."""
    cm = confusion_matrix(all_labels, all_preds)
    cm_normalized = cm.astype("float") / cm.sum(axis=1, keepdims=True)

    fig, ax = plt.subplots(figsize=(7, 6))
    disp = ConfusionMatrixDisplay(confusion_matrix=cm_normalized, display_labels=class_names)
    disp.plot(
        ax=ax,
        cmap="Blues",
        values_format=".2f",
        colorbar=True,
        text_kw={"fontsize": 13},
    )
    ax.set_title("Normalized Confusion Matrix", fontsize=15, fontweight="bold")
    ax.set_xlabel("Predicted Label", fontsize=13)
    ax.set_ylabel("True Label", fontsize=13)

    fig.tight_layout()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    print(f"  [✓] Confusion matrix saved to {save_path}")
    plt.close(fig)


def print_classification_metrics(
    all_labels: np.ndarray,
    all_preds: np.ndarray,
    class_names: list[str],
) -> None:
    """Print per-class precision, recall, F1, and support."""
    print("\n" + "=" * 65)
    print("  Classification Report (per-class metrics)")
    print("=" * 65)
    report = classification_report(
        all_labels,
        all_preds,
        target_names=class_names,
        digits=4,
    )
    print(report)


def plot_waveform_grid(
    all_signals: list[np.ndarray],
    all_labels: np.ndarray,
    all_preds: np.ndarray,
    class_names: list[str],
    save_path: Path,
    n_samples_per_class: int = 3,
) -> None:
    """Plot correct and misclassified waveform examples for each class."""
    n_classes = len(class_names)

    correct_indices: list[list[int]] = [[] for _ in range(n_classes)]
    misclassified_indices: list[list[int]] = [[] for _ in range(n_classes)]

    for idx, (true, pred) in enumerate(zip(all_labels, all_preds)):
        if true == pred:
            correct_indices[true].append(idx)
        else:
            misclassified_indices[true].append(idx)

    fig, axes = plt.subplots(
        n_classes,
        2 * n_samples_per_class,
        figsize=(4 * n_samples_per_class, 2.5 * n_classes),
        sharex=True,
    )

    for cls_idx in range(n_classes):
        correct_idx = correct_indices[cls_idx][:n_samples_per_class]
        for col, sample_idx in enumerate(correct_idx):
            ax = axes[cls_idx, col]
            ax.plot(all_signals[sample_idx], color="green", alpha=0.8)
            ax.set_ylim(-4, 4)
            if col == 0:
                ax.set_ylabel(class_names[cls_idx], fontsize=10, fontweight="bold")
            if cls_idx == 0:
                ax.set_title(f"Correct\n{col+1}", fontsize=9, color="green")

        mis_idx = misclassified_indices[cls_idx][:n_samples_per_class]
        for col, sample_idx in enumerate(mis_idx):
            ax_offset = n_samples_per_class + col
            ax = axes[cls_idx, ax_offset]
            pred_label = all_preds[sample_idx]
            ax.plot(all_signals[sample_idx], color="red", alpha=0.8)
            ax.set_ylim(-4, 4)
            if cls_idx == 0:
                ax.set_title(f"→ {class_names[pred_label]}\n{col+1}", fontsize=9, color="red")

        for col in range(len(mis_idx), n_samples_per_class):
            ax_offset = n_samples_per_class + col
            axes[cls_idx, ax_offset].axis("off")

    fig.suptitle(
        "Waveform Examples: Correct (green) vs Misclassified (red → predicted class)",
        fontsize=13,
        fontweight="bold",
        y=1.02,
    )
    fig.tight_layout()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    print(f"  [✓] Waveform grid saved to {save_path}")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Visualize ECG classifier predictions")
    parser.add_argument("--config", type=str, default="config.yaml", help="Path to config YAML")
    parser.add_argument(
        "--checkpoint",
        type=str,
        default="checkpoints/best_model.pt",
        help="Path to model checkpoint (.pt)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="figures",
        help="Directory to save output figures",
    )
    parser.add_argument(
        "--device",
        type=str,
        default="auto",
        help="Device: auto, cpu, cuda, mps",
    )
    args = parser.parse_args()

    # ── Setup ──────────────────────────────────────────────────────────
    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)

    device = get_device(args.device)
    print(f"  Device: {device}")

    # ── Load config & data ────────────────────────────────────────────
    config = load_config(args.config)
    _, val_loader, source = build_dataloaders(config)
    print(f"  Data source: {source}")
    print(f"  Validation samples: {len(val_loader.dataset)}")

    # ── Build model & load checkpoint ─────────────────────────────────
    config["model"]["name"] = "resnet1d_se"
    config["model"]["kernel_size"] = 15
    config["model"]["reduction"] = 4
    model = build_model(config).to(device)
    checkpoint = torch.load(args.checkpoint, map_location=device, weights_only=True)
    model.load_state_dict(checkpoint)
    print(f"  Checkpoint loaded from: {args.checkpoint}")
    print(f"  Model: {config['model']['name']}")

    # ── Collect predictions ───────────────────────────────────────────
    all_signals, all_labels, all_preds = collect_predictions(model, val_loader, device)
    overall_acc = (all_preds == all_labels).mean()
    print(f"  Validation accuracy: {overall_acc:.4f} ({overall_acc * 100:.2f}%)")

    class_names = CINC2017_LABEL_NAMES  # ["Normal", "AF", "Other", "Noisy"]

    # ── 1. Confusion matrix ───────────────────────────────────────────
    cm_path = output_dir / "confusion_matrix.pdf"
    plot_confusion_matrix(all_labels, all_preds, class_names, cm_path)

    cm_png_path = output_dir / "confusion_matrix.png"
    plot_confusion_matrix(all_labels, all_preds, class_names, cm_png_path)

    # ── 2. Per-class metrics ──────────────────────────────────────────
    print_classification_metrics(all_labels, all_preds, class_names)

    # ── 3. Waveform grid ──────────────────────────────────────────────
    wave_path = output_dir / "waveform_examples.pdf"
    plot_waveform_grid(
        all_signals, all_labels, all_preds, class_names,
        wave_path, n_samples_per_class=3,
    )

    wave_png_path = output_dir / "waveform_examples.png"
    plot_waveform_grid(
        all_signals, all_labels, all_preds, class_names,
        wave_png_path, n_samples_per_class=3,
    )

    print("\n  All figures saved to:", output_dir.resolve())


if __name__ == "__main__":
    main()