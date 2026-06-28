# ECG Arrhythmia Classification

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue)]()
[![PyTorch 2.x](https://img.shields.io/badge/PyTorch-2.x-red)]()
[![License MIT](https://img.shields.io/badge/license-MIT-green)]()

Single-lead ECG classification on **PhysioNet/CinC Challenge 2017** using 1D convolutional and residual networks with Squeeze-and-Excitation attention.

📄 [Technical Report](notes/technical-report/report.pdf)

**4-class classification:** Normal (N), Atrial Fibrillation (A), Other (O), Noisy (~)

**Best model:** ResNet1D_SE — **84.29%** validation accuracy

---

## Results

| Model | Kernel | Mean Acc (3 seeds) | Best Acc |
|-------|--------|-------------------|----------|
| ECGCNN_Deep | 63 | 75.42% | 77.43% |
| ECGCNN_Deep_SE | 63 | 75.79% | 76.55% |
| ResNet1D | 15 | 82.75% | 83.59% |
| **ResNet1D_SE** 🏆 | **15** | **82.94%** | **84.29%** |

## Visualizations

### Confusion Matrix
![Confusion Matrix](figures/confusion_matrix.png)

### Grad-CAM Heatmaps
![Grad-CAM](figures/gradcam_heatmaps.png)

*Grad-CAM visualization showing model attention on QRS complexes and ST segments.*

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
    ├── experiment-log.md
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
