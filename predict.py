"""Single ECG signal inference script.

Usage:
    python predict.py --checkpoint checkpoints/best_model.pt --file path/to/signal.npy
    python predict.py --checkpoint checkpoints/best_model.pt --record path/to/record
    python predict.py --checkpoint checkpoints/best_model.pt --values "0.1,0.2,-0.1,..."
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import wfdb
from scipy.signal import resample

from dataset import CINC2017_LABEL_NAMES
from model import build_model
from utils import get_device, load_config


# 默认配置路径
DEFAULT_CONFIG = "config.yaml"
DEFAULT_CHECKPOINT = "checkpoints/best_model.pt"
SEGMENT_LENGTH = 1500


def preprocess_signal(signal: np.ndarray, target_length: int = SEGMENT_LENGTH) -> np.ndarray:
    """预处理单条 ECG 信号：重采样 + z-score 归一化 + 转 (1, 1, T)。"""
    # 重采样到目标长度
    if len(signal) != target_length:
        signal = resample(signal, target_length)
    
    # z-score 归一化
    signal = signal.astype(np.float32)
    signal = (signal - signal.mean()) / (signal.std() + 1e-8)
    
    # 添加 batch 和 channel 维度: (T,) -> (1, 1, T)
    return signal.reshape(1, 1, -1)


def load_signal_from_file(file_path: str) -> np.ndarray:
    """从 .npy 或 .csv 文件加载信号。"""
    path = Path(file_path)
    if path.suffix == ".npy":
        signal = np.load(path)
    elif path.suffix == ".csv":
        signal = np.loadtxt(path, delimiter=",")
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}. Use .npy or .csv")
    
    if signal.ndim == 2:
        signal = signal[:, 0]  # 多通道取第一通道
    return signal.flatten()


def load_signal_from_record(record_path: str) -> np.ndarray:
    """从 WFDB 记录加载信号。"""
    record = wfdb.rdrecord(record_path)
    signal = record.p_signal[:, 0]  # 取第一通道
    return signal


@torch.no_grad()
def predict(
    model: nn.Module,
    signal_tensor: torch.Tensor,
    device: torch.device,
    class_names: list[str],
) -> tuple[str, float, dict[str, float]]:
    """推理单条信号，返回 (预测类别名, 概率, 所有类别概率字典)。"""
    model.eval()
    signal_tensor = signal_tensor.to(device)
    
    output = model(signal_tensor)          # (1, n_classes)
    probs = torch.softmax(output, dim=1)   # (1, n_classes)
    
    pred_idx = probs.argmax(dim=1).item()
    pred_class = class_names[pred_idx]
    pred_prob = probs[0, pred_idx].item()
    
    prob_dict = {
        name: probs[0, i].item()
        for i, name in enumerate(class_names)
    }
    
    return pred_class, pred_prob, prob_dict


def format_output(pred_class: str, pred_prob: float, prob_dict: dict[str, float]) -> str:
    """格式化输出结果。"""
    lines = []
    lines.append(f"Predicted class: {pred_class} (probability: {pred_prob:.4f})")
    lines.append("Class probabilities:")
    for name, prob in prob_dict.items():
        marker = " ←" if name == pred_class else ""
        lines.append(f"  {name:10s}: {prob:.4f}{marker}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Inference on single ECG signal")
    
    # 输入方式（三选一）
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--file", type=str, default=None,
        help="Path to .npy or .csv file containing ECG signal",
    )
    input_group.add_argument(
        "--record", type=str, default=None,
        help="Path to WFDB record (for CinC 2017 data)",
    )
    input_group.add_argument(
        "--values", type=str, default=None,
        help="Comma-separated ECG signal values, e.g. '0.1,0.2,-0.1,...'",
    )
    
    # 模型配置
    parser.add_argument(
        "--checkpoint", type=str, default=DEFAULT_CHECKPOINT,
        help="Path to model checkpoint (.pt)",
    )
    parser.add_argument(
        "--config", type=str, default=DEFAULT_CONFIG,
        help="Path to config YAML",
    )
    parser.add_argument(
        "--device", type=str, default="auto",
        help="Device: auto, cpu, cuda, mps",
    )
    parser.add_argument(
        "--segment-length", type=int, default=SEGMENT_LENGTH,
        help="Target segment length for resampling",
    )
    
    args = parser.parse_args()
    
    # ── Setup ──────────────────────────────────────────────────
    device = get_device(args.device)
    print(f"Device: {device}")
    
    config = load_config(args.config)
    # 强制使用 ResNet1D_SE 架构（最佳 checkpoint 对应的模型）
    config["model"]["name"] = "resnet1d_se"
    config["model"]["kernel_size"] = 15
    config["model"]["reduction"] = 4
    model = build_model(config).to(device)
    checkpoint = torch.load(args.checkpoint, map_location=device, weights_only=True)
    model.load_state_dict(checkpoint)
    print(f"Model loaded from: {args.checkpoint}")
    
    class_names = CINC2017_LABEL_NAMES  # ["Normal", "AF", "Other", "Noisy"]
    
    # ── Load signal ────────────────────────────────────────────
    if args.file:
        print(f"Loading signal from file: {args.file}")
        signal = load_signal_from_file(args.file)
    elif args.record:
        print(f"Loading signal from record: {args.record}")
        signal = load_signal_from_record(args.record)
    elif args.values:
        signal = np.array([float(v.strip()) for v in args.values.split(",")])
    
    print(f"Signal length: {len(signal)} points")
    
    # ── Preprocess & predict ───────────────────────────────────
    signal_tensor = torch.from_numpy(preprocess_signal(signal, args.segment_length))
    
    pred_class, pred_prob, prob_dict = predict(model, signal_tensor, device, class_names)
    
    # ── Output ─────────────────────────────────────────────────
    print("\n" + "=" * 50)
    print("  Inference Result")
    print("=" * 50)
    print(format_output(pred_class, pred_prob, prob_dict))
    print("=" * 50)


if __name__ == "__main__":
    main()
