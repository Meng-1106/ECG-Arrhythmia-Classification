# ECG Arrhythmia Classification (CinC 2017)

Mac + Cursor + PyTorch project for learning physiological signal ML and building a research portfolio.

**Dataset**: [PhysioNet/CinC Challenge 2017](https://physionet.org/content/challenge-2017/1.0.0/) — 4-class single-lead ECG (Normal / AF / Other / Noisy).

## Quick start

```bash
# 1. Activate your conda env
conda activate biosignal
# (first time only) pip install -r requirements.txt

# 2. Smoke test with dummy data (no download needed)
python train.py --dataset dummy --epochs 3

# 3. Download real data (optional, ~150MB)
bash scripts/download_cinc2017.sh

# 4. Train on CinC 2017
python train.py --dataset cinc2017 --epochs 20

# 5. Switch model
python train.py --dataset cinc2017 --model lstm
```

## Project layout

```
ecg-project/
├── config.yaml       # hyperparameters
├── dataset.py        # ECGDataset + CinC 2017 loader
├── model.py          # CNN + LSTM
├── train.py          # training loop
├── utils.py          # device, seed, early stopping
├── scripts/
│   └── download_cinc2017.sh
└── notes/            # research notes (fill daily)
```

## Day 1 checklist (today)

### Morning — Tensor & shape (2.5h)

- [ ] Run `python scripts/verify_env.py` — confirm PyTorch + MPS
- [ ] Open Jupyter, practice tensor ops from PyTorch 60min blitz (sections 1–2)
- [ ] Answer: ECG batch shape is `(B, C, T)` — why is batch first?

### Afternoon — Data loading (1.5h)

- [ ] Run `python train.py --dataset dummy --epochs 1` — confirm pipeline works
- [ ] (Optional) Download CinC 2017: `bash scripts/download_cinc2017.sh`
- [ ] Read `dataset.py` — trace shape from file → `(1, 1500)` → DataLoader `(32, 1, 1500)`

### Evening — Git & notes (30min)

- [ ] `git init && git add -A && git commit -m "init: ecg cinc2017 project skeleton"`
- [ ] Fill `notes/daily-log.md` — 3 lines: done / stuck / tomorrow

### Day 1 pass criteria

You can explain without looking at code:

1. Why Conv1d expects input `(batch, channels, time)`?
2. What z-score normalization does per sample?
3. What happens to shape in `DataLoader(batch_size=32)`?

## Device notes (Mac)

| Task | Where |
|------|-------|
| Debug, dummy runs, shape tests | Local MPS (`device: auto`) |
| Full 20-epoch training, ablation (12 runs) | Cloud GPU (AutoDL / Colab) |

## AI usage (Cursor / DeepSeek)

- **OK**: explain errors, clarify concepts, review your code after you wrote it
- **Not OK**: paste full Dataset / model / train loop without understanding

**Ultimate test (Week 4)**: close all AI, write Dataset + CNN + train loop from blank file in 35 min.

## Roadmap

| Week | Milestone |
|------|-----------|
| 1 | Baseline CNN + WandB curve → tag `v0.1` |
| 2 | Hand-write nn.Module CNN/LSTM + early stopping → `v2.0` |
| 3 | kernel_size ablation (3 seeds) → `v3.0` |
| 4 | Reproduce 1 paper baseline + Research Summary → `v4.0` |
| 5 | EndoNet notes + video frame pipeline (Surgical AI prep) |
