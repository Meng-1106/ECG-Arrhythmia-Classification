# ECG Arrhythmia Classification (CinC 2017)

Single-lead ECG classification on [PhysioNet/CinC Challenge 2017](https://physionet.org/content/challenge-2017/1.0.0/) dataset using 1D convolutional neural networks and ResNet architectures with Squeeze-and-Excitation attention.

**4-class classification**: Normal (N), Atrial Fibrillation (A), Other (O), Noisy (~)

**Final best model**: ResNet1D_SE — **84.29%** validation accuracy

---

## Models

| Model | Description |
|-------|-------------|
| **ECGCNN_Deep** | 3-layer Conv1d (kernel=63) with BatchNorm |
| **ECGCNN_Deep_SE** | ECGCNN_Deep + Squeeze-and-Excitation blocks on all 3 conv layers (reduction=16) |
| **ResNet1D** | 6-block residual network (13 conv layers) with skip connections |
| **ResNet1D_SE** | ResNet1D + SE blocks on all residual blocks (reduction=4) |

All models accept input shape `(batch, 1, 1500)` and output 4-class logits.

---

## Results

| Model | Kernel | Params | Mean Acc (3 seeds) | Best Acc |
|-------|--------|--------|-------------------|----------|
| ECGCNN_Deep | 63 | ~54K | 77.43% | 77.43% |
| ECGCNN_Deep_SE | 63 | ~57K | 75.79% | 76.55% |
| ResNet1D | 15 | ~427K | 82.75% | 83.59% |
| **ResNet1D_SE** 🏆 | **15** | ~432K | **82.94%** | **84.29%** |

**Key findings**:
- ResNet1D outperforms CNN_Deep by **+5.3%** (82.75% vs 77.43%)
- SE blocks provide marginal gain on ResNet (+0.2%) but degrade on plain CNN (-1.6%)
- ResNet optimal kernel=15 (vs CNN_Deep optimal kernel=63)
- Models converge within 25-35 epochs with Adam + ReduceLROnPlateau

---

## Usage

### Setup

```bash
conda create -n biosignal python=3.11
conda activate biosignal
pip install -r requirements.txt
```

### Data

```bash
bash scripts/download_cinc2017.sh
```

### Train

```bash
# Basic training
python train.py --model resnet1d_se --kernel_size 15 --reduction 4 --epochs 100

# Override config options
python train.py --model resnet1d --kernel_size 15 --lr 1e-3 --seed 42

# Use specific config file
python train.py --config config.yaml --model resnet1d_se
```

### Visualize

```bash
python visualize.py --checkpoint checkpoints/best_model.pt
```

Generates:
- `figures/confusion_matrix.pdf` / `.png` — normalized confusion matrix
- `figures/waveform_examples.pdf` / `.png` — correct vs misclassified ECG traces
- Console output: per-class precision, recall, F1-score

### Supported models

| `--model` | Class |
|-----------|-------|
| `cnn` | ECGCNN (2-layer) |
| `cnn_deep` | ECGCNN_Deep (3-layer) |
| `cnn_deep_se` | ECGCNN_Deep_SE |
| `lstm` | ECGLSTM (bidirectional) |
| `lstm_cnn` | Conv1d + Bidirectional LSTM |
| `resnet1d` | ResNet1D |
| `resnet1d_se` | ResNet1D + SE |

---

## Project Structure

```
ecg-project/
├── config.yaml              # Hyperparameter configuration
├── dataset.py               # ECGDataset + CinC 2017 loader
├── model.py                 # All model architectures
├── train.py                 # Training script with CLI args
├── visualize.py             # Confusion matrix + waveform plots
├── utils.py                 # Device, seed, early stopping utilities
├── requirements.txt         # Python dependencies
├── scripts/
│   └── download_cinc2017.sh # Data download script
├── checkpoints/
│   └── best_model.pt        # Best checkpoint (auto-saved)
├── figures/                 # Visualization output
├── notes/
│   ├── daily-log.md         # Daily progress log
│   └── experiment-log.md    # Detailed experiment records
└── README.md
```

---

## Requirements

- Python 3.11+
- PyTorch 2.x
- torchaudio, torchvision
- scikit-learn, matplotlib
- wfdb, scipy, pandas, numpy
- pyyaml, tqdm

Hardware: Apple Silicon (MPS) / NVIDIA GPU (CUDA) / CPU

---

## Experiment Log

Detailed experiment records with hypotheses, configurations, and results are maintained in [`notes/experiment-log.md`](notes/experiment-log.md).

---

## License

MIT