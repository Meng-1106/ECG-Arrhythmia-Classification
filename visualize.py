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

class GradCAM1D:
    """1D Grad-CAM for ECG signal classification models.
    
    Usage:
        gradcam = GradCAM1D(model, model.layer3)
        heatmap = gradcam.generate(x, class_idx=predicted_class)
    """
    
    def __init__(self, model: nn.Module, target_layer: nn.Module):
        self.model = model
        self.target_layer = target_layer
        self.activations: torch.Tensor | None = None
        self.gradients: torch.Tensor | None = None
        
        # 注册前向 hook 捕获目标层的输出
        self.target_layer.register_forward_hook(self._save_activation)
        # 注册反向 hook 捕获目标层的梯度
        self.target_layer.register_full_backward_hook(self._save_gradient)
    
    def _save_activation(self, module, input, output):
        self.activations = output.detach()
    
    def _save_gradient(self, module, grad_input, grad_output):
        self.gradients = grad_output[0].detach()
    
    def generate(
        self,
        x: torch.Tensor,           # (1, 1, T)
        class_idx: int | None = None,
    ) -> np.ndarray:
        """生成 Grad-CAM 热力图，返回长度为 T 的一维数组 (0~1 归一化)。"""
        self.model.zero_grad()
        
        # 1. 前向传播（activations 会通过 hook 自动保存）
        out = self.model(x)         # (1, n_classes)
        
        if class_idx is None:
            class_idx = out.argmax(dim=1).item()
        
        # 2. 计算目标类别的 score 并反向传播
        score = out[0, class_idx]
        score.backward()
        
        # 3. 检查是否有梯度
        if self.gradients is None:
            raise RuntimeError("No gradients captured. Check target_layer.")
        
        # 4. 计算通道权重: 对梯度做全局平均池化 (空间维度)
        # gradients shape: (1, C, L_act), activations shape: (1, C, L_act)
        weights = self.gradients.mean(dim=2, keepdim=True)   # (1, C, 1)
        
        # 5. 加权求和 + ReLU
        cam = torch.sum(weights * self.activations, dim=1)  # (1, L_act)
        cam = torch.relu(cam)                               # 只保留正贡献
        
        # 6. 上采样到原始信号长度
        cam = cam.squeeze(0)                                 # (L_act,)
        cam = cam.cpu().numpy()
        
        # 线性插值上采样到原始长度 T
        original_length = x.shape[-1]
        cam_resized = np.interp(
            np.linspace(0, len(cam) - 1, original_length),
            np.arange(len(cam)),
            cam,
        )
        
        # 7. 归一化到 [0, 1]
        cam_min, cam_max = cam_resized.min(), cam_resized.max()
        if cam_max > cam_min:
            cam_resized = (cam_resized - cam_min) / (cam_max - cam_min)
        else:
            cam_resized = np.zeros_like(cam_resized)
        
        return cam_resized
    
def plot_gradcam_comparison(
    model: nn.Module,
    loader: DataLoader,
    class_names: list[str],
    device: torch.device,
    save_path: Path,
    n_samples_per_class: int = 2,
) -> None:
    """对每个类别选取样本，绘制原始波形 + Grad-CAM 叠加对比图。"""
    model.eval()
    
    # 收集所有预测结果
    all_signals, all_labels, all_preds = collect_predictions(model, loader, device)
    
    # 为每个类别选取预测正确的样本
    class_samples: list[list[int]] = [[] for _ in range(len(class_names))]
    for idx, (true, pred) in enumerate(zip(all_labels, all_preds)):
        if true == pred and len(class_samples[true]) < n_samples_per_class:
            class_samples[true].append(idx)
    
    # 初始化 GradCAM（hook 到 ResNet 的最后一个残差层）
    gradcam = GradCAM1D(model, model.layer3)
    
    n_classes = len(class_names)
    fig, axes = plt.subplots(
        n_classes,
        n_samples_per_class,
        figsize=(5 * n_samples_per_class, 2.5 * n_classes),
        sharex=True,
        sharey=True,
    )
    
    # 处理单数行列的情况
    if n_classes == 1:
        axes = axes.reshape(1, -1)
    if n_samples_per_class == 1:
        axes = axes.reshape(-1, 1)
    
    for cls_idx in range(n_classes):
        for col, sample_idx in enumerate(class_samples[cls_idx]):
            ax = axes[cls_idx, col]
            
            signal = all_signals[sample_idx]        # (T,)
            
            # 构建模型输入 (1, 1, T)
            x_tensor = torch.from_numpy(signal).unsqueeze(0).unsqueeze(0).float().to(device)
            
            # 生成 Grad-CAM 热力图
            heatmap = gradcam.generate(x_tensor, class_idx=cls_idx)
            
            # 绘制原始波形（灰色）
            ax.plot(signal, color="black", alpha=0.6, linewidth=1.0, label="ECG signal")
            
            # 叠加 Grad-CAM 热力图（红色半透明填充）
            ax.fill_between(
                np.arange(len(signal)),
                signal,
                where=(heatmap > 0.3),
                interpolate=True,
                alpha=heatmap * 0.5,
                color="red",
                label="High attention" if col == 0 and cls_idx == 0 else "",
            )
            
            ax.set_ylim(-4, 4)
            ax.set_xlim(0, len(signal))
            
            if col == 0:
                ax.set_ylabel(class_names[cls_idx], fontsize=11, fontweight="bold")
            
            if cls_idx == 0:
                ax.set_title(f"Sample {col+1}", fontsize=10)
    
    # 隐藏空白子图
    for cls_idx in range(n_classes):
        for col in range(len(class_samples[cls_idx]), n_samples_per_class):
            axes[cls_idx, col].axis("off")
    
    fig.suptitle(
        "Grad-CAM Heatmaps: Model Attention on ECG Signals",
        fontsize=14,
        fontweight="bold",
        y=1.02,
    )
    fig.tight_layout()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    print(f"  [✓] Grad-CAM heatmaps saved to {save_path}")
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
    parser.add_argument(
    "--gradcam",
    action="store_true",
    help="Generate Grad-CAM heatmaps showing model attention",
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

    # ── 4. Grad-CAM heatmaps ──────────────────────────────────────────
    if args.gradcam:
        gradcam_path = output_dir / "gradcam_heatmaps.pdf"
        plot_gradcam_comparison(
            model, val_loader, class_names, device,
            gradcam_path, n_samples_per_class=2
        )
    gradcam_png_path = output_dir / "gradcam_heatmaps.png"
    plot_gradcam_comparison(
        model, val_loader, class_names, device,
        gradcam_png_path, n_samples_per_class=2
    )
    print("\n  All figures saved to:", output_dir.resolve())


if __name__ == "__main__":
    main()