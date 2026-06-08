# Day 1 任务清单（2026.6.8 周日）

> 今天目标：跑通 pipeline + 理解 tensor shape + 读懂 dataset.py
>
> 预计时间：4 小时（2.5h 编码 + 0.5h 读代码 + 0.5h 笔记/git + 0.5h PyTorch 教程）

---

## 上午（2.5h）

### 1. 环境验证（15 min）

```bash
conda activate biosignal
cd ~/ecg-project
python scripts/verify_env.py
```

确认：PyTorch 版本、MPS 是否可用、依赖全部 OK

### 2. 跑通 pipeline（15 min）

```bash
python train.py --dataset dummy --epochs 3
```

确认：看到 Epoch 输出、无报错、checkpoints/best_model.pt 生成

### 3. PyTorch tensor 练习（1h）

打开 Jupyter 或新建 `playground/day1_tensor.ipynb`，边敲边练：

```python
import torch

# 模拟 ECG：32 样本，1 导联，1500 采样点
t = torch.randn(32, 1, 1500)
print(t.shape)  # torch.Size([32, 1, 1500])

# 增加维度
t2 = t.unsqueeze(-1)
print(t2.shape)

# 维度换位
t3 = t.permute(0, 2, 1)
print(t3.shape)  # (32, 1500, 1) — LSTM 需要的格式

# 试 MPS（如果可用）
if torch.backends.mps.is_available():
    t_gpu = t.to("mps")
    print("MPS OK")
```

资源：PyTorch 官方 60min blitz 前两节
https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html

### 4. 精读 dataset.py（1h）

打开 `dataset.py`，回答以下问题（写进 daily-log）：

1. `ECGDataset.__getitem__` 返回的 x shape 是什么？
2. z-score 归一化在哪一步做？为什么 per-sample？
3. `load_cinc2017` 怎么把不等长信号变成固定 1500 点？
4. DataLoader batch_size=32 后，X.shape 是什么？

---

## 下午（1h）

### 5. 画 shape 变化图（30 min）

在白纸或 notes 里画：

```
原始信号 (T,) → resample → (1500,) → reshape → (1, 1500)
→ ECGDataset → (1, 1500) → DataLoader → (32, 1, 1500)
→ Conv1d → (32, 16, 1500) → ... → (32, 4)
```

### 6. Git + 笔记（30 min）

```bash
git add -A
git commit -m "day1: tensor ops and pipeline smoke test"
```

填写 `notes/daily-log.md`

---

## Day 1 检验（必须能回答）

1. Conv1d 为什么要求输入 `(batch, channels, time)` 而不是 `(batch, time, channels)`？
2. batch 维度为什么在最前面？
3. z-score 归一化 `(x - mean) / std` 的作用是什么？

---

## 明天（Day 2）预告

- 精读 model.py，画 CNN forward shape 变化
- 空白文件手写最简 ECGDataset
- 对比手写版 vs 项目版
