"""ECG classification models."""

from __future__ import annotations

import torch
import torch.nn as nn

class SEBlock(nn.Module):
    """Squeeze-and-Excitation block for 1D signals."""
    
    def __init__(self, channels: int, reduction: int = 16):
        super().__init__()
        self.squeeze = nn.AdaptiveAvgPool1d(1)
        self.excitation = nn.Sequential(
            nn.Linear(channels, channels // reduction),
            nn.ReLU(),
            nn.Linear(channels // reduction, channels),
            nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, C, T)
        B, C, T = x.shape
        y = self.squeeze(x)           # (B, C, 1)
        y = y.view(B, C)              # (B, C)
        y = self.excitation(y)        # (B, C)
        y = y.view(B, C, 1)           # (B, C, 1)
        return x * y                  # 广播相乘

class ECGCNN(nn.Module):
    def __init__(self, n_classes: int = 4, kernel_size: int = 5):
        super().__init__()
        padding = kernel_size // 2
        self.conv1 = nn.Conv1d(1, 16, kernel_size=kernel_size, padding=padding)
        self.bn1 = nn.BatchNorm1d(16)
        self.conv2 = nn.Conv1d(16, 32, kernel_size=kernel_size, padding=padding)
        self.bn2 = nn.BatchNorm1d(32)
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(32, n_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = torch.relu(self.bn1(self.conv1(x)))
        x = torch.relu(self.bn2(self.conv2(x)))
        x = self.pool(x)
        x = x.view(x.size(0), -1)
        return self.fc(x)
    
class ECGCNN_Deep(nn.Module):
    def __init__(self,n_classes=4,kernel_size=5):
        super().__init__()
        padding = kernel_size // 2
        self.conv1 = nn.Conv1d(1,16,kernel_size=kernel_size,padding=padding)
        self.bn1 = nn.BatchNorm1d(16)
        self.conv2 = nn.Conv1d(16,32,kernel_size=kernel_size,padding=padding)
        self.bn2 = nn.BatchNorm1d(32)
        self.conv3 = nn.Conv1d(32,64,kernel_size=kernel_size,padding=padding)
        self.bn3 = nn.BatchNorm1d(64)
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(64,n_classes)


    def forward(self,x):
        x = torch.relu(self.bn1(self.conv1(x)))
        x = torch.relu(self.bn2(self.conv2(x)))
        x = torch.relu(self.bn3(self.conv3(x)))
        x = self.pool(x)
        x = x.view(x.size(0),-1)
        return self.fc(x)
    
class ECGCNN_Deep_SE(nn.Module):
    """ECGCNN_Deep + SE block after each convolution."""
    
    def __init__(self, n_classes=4, kernel_size=5, reduction=16):
        super().__init__()
        padding = kernel_size // 2
        
        self.conv1 = nn.Conv1d(1, 16, kernel_size=kernel_size, padding=padding)
        self.bn1 = nn.BatchNorm1d(16)
        self.se1 = SEBlock(16, reduction)
        
        self.conv2 = nn.Conv1d(16, 32, kernel_size=kernel_size, padding=padding)
        self.bn2 = nn.BatchNorm1d(32)
        self.se2 = SEBlock(32, reduction)
        
        self.conv3 = nn.Conv1d(32, 64, kernel_size=kernel_size, padding=padding)
        self.bn3 = nn.BatchNorm1d(64)
        self.se3 = SEBlock(64, reduction)
        
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(64, n_classes)

    def forward(self, x):
        x = torch.relu(self.bn1(self.conv1(x)))
        x = self.se1(x)
        x = torch.relu(self.bn2(self.conv2(x)))
        x = self.se2(x)
        x = torch.relu(self.bn3(self.conv3(x)))
        x = self.se3(x)
        x = self.pool(x)
        x = x.view(x.size(0), -1)
        return self.fc(x)
    
class ECGCNN_Deep_SE1(nn.Module):
    """ECGCNN_Deep + SE block only on the last conv layer."""
    
    def __init__(self, n_classes=4, kernel_size=5, reduction=16):
        super().__init__()
        padding = kernel_size // 2
        
        self.conv1 = nn.Conv1d(1, 16, kernel_size=kernel_size, padding=padding)
        self.bn1 = nn.BatchNorm1d(16)
        
        self.conv2 = nn.Conv1d(16, 32, kernel_size=kernel_size, padding=padding)
        self.bn2 = nn.BatchNorm1d(32)
        
        self.conv3 = nn.Conv1d(32, 64, kernel_size=kernel_size, padding=padding)
        self.bn3 = nn.BatchNorm1d(64)
        self.se3 = SEBlock(64, reduction)
        
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(64, n_classes)

    def forward(self, x):
        x = torch.relu(self.bn1(self.conv1(x)))
        x = torch.relu(self.bn2(self.conv2(x)))
        x = torch.relu(self.bn3(self.conv3(x)))
        x = self.se3(x)
        x = self.pool(x)
        x = x.view(x.size(0), -1)
        return self.fc(x)


class ECGLSTM(nn.Module):
    def __init__(
        self,
        n_classes: int = 4,
        hidden_size: int = 128,
        n_layers: int = 2,
        dropout: float = 0.3,
    ):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=1,
            hidden_size=hidden_size,
            num_layers=n_layers,
            batch_first=True,
            bidirectional=True,
            dropout=dropout if n_layers > 1 else 0.0,
        )
        self.fc = nn.Linear(hidden_size * 2, n_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # (B, 1, T) -> (B, T, 1)
        x = x.permute(0, 2, 1)
        out, _ = self.lstm(x)
        out = out[:, -1, :]
        return self.fc(out)


def build_model(config: dict) -> nn.Module:
    model_cfg = config["model"]
    name = model_cfg["name"].lower()
    if name == "cnn":
        return ECGCNN(
            n_classes=model_cfg["n_classes"],
            kernel_size=model_cfg.get("kernel_size", 5),
        )
    if name == "cnn_deep":
        return ECGCNN_Deep(
            n_classes=model_cfg["n_classes"],
            kernel_size=model_cfg.get("kernel_size", 5)
        )
    if name == "cnn_deep_se1":
        return ECGCNN_Deep_SE1(
            n_classes=model_cfg["n_classes"],
            kernel_size=model_cfg.get("kernel_size", 5),
            reduction=model_cfg.get("reduction", 16)
        )
    if name == "lstm":
        return ECGLSTM(
            n_classes=model_cfg["n_classes"],
            hidden_size=model_cfg.get("hidden_size", 128),
            n_layers=model_cfg.get("n_layers", 2),
        )
    if name == "cnn_deep_se":
        return ECGCNN_Deep_SE(
            n_classes=model_cfg["n_classes"],
            kernel_size=model_cfg.get("kernel_size", 5),
            reduction=model_cfg.get("reduction", 16)
        )
    raise ValueError(f"Unknown model: {name}")
