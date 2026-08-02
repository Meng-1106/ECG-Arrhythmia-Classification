# ECG Arrhythmia Classification

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue)]()
[![PyTorch 2.x](https://img.shields.io/badge/PyTorch-2.x-red)]()
[![License MIT](https://img.shields.io/badge/license-MIT-green)]()

Single-lead ECG classification on **PhysioNet/CinC Challenge 2017** using 1D residual networks with Squeeze-and-Excitation attention. This project demonstrates a complete biomedical-signal deep learning pipeline — preprocessing, temporal modeling, attention, and interpretability (Grad-CAM) — with a systematic comparison of architectures.

📄 [Technical Report](notes/technical-report/report.pdf)

**4-class classification:** Normal (N), Atrial Fibrillation (A), Other (O), Noisy (~)

**Final model:** ResNet1D_SE — **89.21%** validation accuracy, **0.854 macro-F1** (clean held-out validation set)

---

## Results

### Final Model (clean validation set)

| Metric | Value |
|--------|-------|
| Accuracy | 89.21% |
| Macro-F1 | 0.8540 |
| Normal F1 | 0.9298 |
| AF F1 | 0.8643 |
| Other F1 | 0.8323 |
| Noisy F1 | 0.7895 |

### Architecture Ablation

Architecture exploration across 3 seeds to inform model selection. Key findings: residual connections provide the largest performance gain (+7.3 pp over plain deep CNNs); SE blocks add a smaller but consistent gain; optimal kernel sizes are architecture-dependent (CNNs favor large kernels, ResNets work best with small kernels).

| Model | Kernel | Mean Acc (3 seeds) | Best Acc |
|-------|--------|-------------------|----------|
| ECGCNN_Deep | 63 | 75.42% | 77.43% |
| ECGCNN_Deep_SE | 63 | 75.79% | 76.55% |
| ResNet1D | 15 | 82.75% | 83.59% |
| **ResNet1D_SE** | **15** | **82.94%** | **84.29%** |

*The final model checkpoint was re-evaluated on a clean (non-augmented) validation set for final reporting.*

## Visualizations

### Confusion Matrix
![Confusion Matrix](figures/confusion_matrix.png)

### Grad-CAM Heatmaps
![Grad-CAM](figures/gradcam_heatmaps.png)

*Grad-CAM visualization showing model attention on QRS complexes and ST segments.*

---

## Data & Preprocessing

- **Dataset:** PhysioNet/CinC Challenge 2017 training set — 8,528 single-lead ECG recordings (9–60 s, 300 Hz), labeled Normal / AF / Other / Noisy.
- **Split:** Stratified 80/20 train/validation split by record (each record corresponds to one patient).
- **Preprocessing:** Fixed-length resampling to 1,500 samples; per-sample z-score normalization.
- **Data augmentation (train only):** random scaling (±5%), additive Gaussian noise (σ=0.02), random time shift (±50 samples).

---

## Quick Start

### Setup
```
conda create -n biosignal python=3.11
conda activate biosignal
pip install -r requirements.txt
```

### Data
```
bash scripts/download_cinc2017.sh
```

### Train
```
python train.py --model resnet1d_se --kernel_size 15 --reduction 4
```

### Visualize
```
python visualize.py --checkpoint checkpoints/best_model.pt

python visualize.py --checkpoint checkpoints/best_model.pt --gradcam
```

### Inference (Single Signal)
```
python predict.py --checkpoint checkpoints/best_model.pt --record data/cinc2017/training2017/A00001

python predict.py --checkpoint checkpoints/best_model.pt --file signal.npy

python predict.py --checkpoint checkpoints/best_model.pt --values "0.1,0.2,-0.1,..."
```

---

## Limitations

- **Class imbalance:** the Noisy class has only 57 validation samples (3.3% of the validation set), yielding the lowest F1 score (0.79).
- **Single-dataset evaluation:** no external validation was performed on independent ECG databases.
- **Fixed-length resampling:** recordings of varying durations (9–60 s) are compressed to 1,500 samples, a simplification that may discard some long-range morphology.

## Future Work

The temporal modeling and channel-attention principles used here extend naturally to neural time series. My ongoing work applies similar attention-based architectures to EEG motor-imagery decoding — see related projects below.

## Related Projects

- [BCI Transformer](https://github.com/Meng-1106/bci-transformer) — EEG motor-imagery classification with Transformer architectures (*primary research direction*)
- [LGG MRI Brain Tumor Segmentation](https://github.com/Meng-1106/lgg-mri-segmentation) — medical image segmentation with deep learning

---

## Project Structure

```
ecg-project/
├── .gitignore                    
├── config.yaml                   
├── dataset.py                    
├── model.py                      
├── train.py                      
├── visualize.py                  
├── predict.py                    
├── utils.py                      
├── requirements.txt              
├── data/                         
├── scripts/
│   └── download_cinc2017.sh      
├── checkpoints/
│   └── best_model.pt             
├── figures/
│   ├── confusion_matrix.png      
│   └── gradcam_heatmaps.png      
└── notes/
    └── technical-report/
        └── report.pdf            
```

## Citation

```bibtex
@misc{meng2025ecg,
  author = {Yiwei Meng},
  title = {ECG Arrhythmia Classification},
  year = {2025},
  publisher = {GitHub},
  url = {https://github.com/Meng-1106/ECG-Arrhythmia-Classification}
}
```

## License

MIT
````