"""ECG dataset loaders for CinC 2017 and dummy smoke tests."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import torch
import wfdb
from scipy.signal import resample
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, Dataset
from torch.utils.data import WeightedRandomSampler


# CinC 2017 label mapping
CINC2017_LABELS = {"N": 0, "A": 1, "O": 2, "~": 3}
CINC2017_LABEL_NAMES = ["Normal", "AF", "Other", "Noisy"]


class ECGDataset(Dataset):
    """Generic ECG dataset: signals shape (N, 1, T), labels shape (N,)."""

    def __init__(self, signals: np.ndarray | torch.Tensor, labels: np.ndarray | torch.Tensor,training: bool = True):
        self.signals = torch.as_tensor(signals, dtype=torch.float32)
        self.labels = torch.as_tensor(labels, dtype=torch.long)
        self.training = training  # Flag to control data augmentation

    def __len__(self) -> int:
        return len(self.labels)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, torch.Tensor]:
        x = self.signals[idx].clone()
        #data enhancement(training)
        if self.training:
            #1.Random scaling
            scale = 1.0 + torch.randn(1).item() * 0.05
            x = x * scale
            #2.Random additive noise
            noise = torch.randn_like(x) * 0.02
            x = x + noise
            #3.Random time shift
            shift = torch.randint(-50, 50, (1,)).item()
            x = torch.roll(x, shifts=shift, dims=-1)
        # Per-sample z-score normalization
        x = (x - x.mean()) / (x.std() + 1e-8)
        return x, self.labels[idx]


def _resample_signal(signal: np.ndarray, target_length: int) -> np.ndarray:
    if len(signal) == target_length:
        return signal.astype(np.float32)
    return resample(signal, target_length).astype(np.float32)


def load_cinc2017(data_dir: str | Path, segment_length: int = 1500) -> tuple[np.ndarray, np.ndarray]:
    """Load PhysioNet/CinC Challenge 2017 training set."""
    data_dir = Path(data_dir)
    training_dir = data_dir / "training2017"
    ref_path = data_dir / "REFERENCE.csv"

    if not training_dir.exists() or not ref_path.exists():
        raise FileNotFoundError(
            f"CinC 2017 data not found at {data_dir}. "
            "Run: bash scripts/download_cinc2017.sh"
        )

    refs = pd.read_csv(ref_path, header=None, names=["record", "label"])
    signals, labels = [], []

    for _, row in refs.iterrows():
        record_id = str(row["record"]).strip()
        label_char = str(row["label"]).strip()
        if label_char not in CINC2017_LABELS:
            continue

        record_path = training_dir / record_id
        try:
            record = wfdb.rdrecord(str(record_path))
        except Exception:
            continue

        signal = record.p_signal[:, 0]
        signal = _resample_signal(signal, segment_length)
        signals.append(signal.reshape(1, -1))
        labels.append(CINC2017_LABELS[label_char])

    if not signals:
        raise RuntimeError(f"No records loaded from {training_dir}")

    return np.stack(signals), np.array(labels, dtype=np.int64)


def make_dummy_data(
    n_samples: int = 256,
    segment_length: int = 1500,
    n_classes: int = 4,
    seed: int = 42,
) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    signals = rng.standard_normal((n_samples, 1, segment_length), dtype=np.float32)
    labels = rng.integers(0, n_classes, size=n_samples)
    return signals, labels


def build_dataloaders(
    config: dict,
) -> tuple[DataLoader, DataLoader, str]:
    data_cfg = config["data"]
    train_cfg = config["training"]
    dataset_name = data_cfg["dataset"]
    segment_length = data_cfg["segment_length"]
    seed = data_cfg["seed"]

    if dataset_name == "dummy":
        signals, labels = make_dummy_data(
            segment_length=segment_length,
            n_classes=config["model"]["n_classes"],
            seed=seed,
        )
        source = "dummy (synthetic)"
    elif dataset_name == "cinc2017":
        signals, labels = load_cinc2017(data_cfg["data_dir"], segment_length)
        source = f"CinC 2017 ({len(labels)} records)"
    else:
        raise ValueError(f"Unknown dataset: {dataset_name}")

    train_x, val_x, train_y, val_y = train_test_split(
        signals,
        labels,
        test_size=1 - data_cfg["train_ratio"],
        random_state=seed,
        stratify=labels,
    )

    # class_counts = np.bincount(train_y)
    # class_weights = 1.0 / class_counts
    # sample_weights = class_weights[train_y]
    
    # sampler = WeightedRandomSampler(
    #     weights=sample_weights,
    #     num_samples=len(train_y),
    #     replacement=True
    # )

    train_loader = DataLoader(
        ECGDataset(train_x, train_y, training=True),
        batch_size=train_cfg["batch_size"],
        shuffle=True,
        num_workers=train_cfg.get("num_workers", 0),
    )
    val_loader = DataLoader(
        ECGDataset(val_x, val_y, training=False),
        batch_size=train_cfg["batch_size"],
        shuffle=False,
        num_workers=train_cfg.get("num_workers", 0),
    )
    return train_loader, val_loader, source
