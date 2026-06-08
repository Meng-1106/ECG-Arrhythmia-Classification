# 开学前 12 周准备计划（2026.6.7 → 2026.9 开学）

> **总目标**：9 月第二周前，带着 GitHub portfolio + 消融实验 + 论文笔记 + Research Summary 去找 CityU 导师。
>
> **方向**：ECG 生理信号 → Surgical AI（手术阶段识别）
>
> **环境**：Mac + Cursor + conda `biosignal` + DeepSeek

---

## 开学前必须达成的 5 项交付物

| # | 交付物 | 截止 |
|---|--------|------|
| 1 | GitHub ECG 项目（含消融实验） | Week 6（7.18） |
| 2 | 5+ 篇论文笔记 | Week 8（8.1） |
| 3 | 英文 Research Summary（200–300 词） | Week 10（8.15） |
| 4 | Cholec80 已申请 + 视频解帧 pipeline | Week 8（8.1） |
| 5 | 3–5 位导师 cold email 已发 | Week 10（8.15） |

---

## 12 周总览

| 阶段 | 时间 | 主题 | Tag |
|------|------|------|-----|
| Week 1–2 | 6.7 – 6.20 | 跑通 Pipeline + CinC 2017 baseline | v0.1 |
| Week 3–4 | 6.21 – 7.4 | 关 AI 手写 CNN/LSTM + 工程化 | v2.0 |
| Week 5–6 | 7.5 – 7.18 | kernel_size 消融实验 | v3.0 |
| Week 7–8 | 7.19 – 8.1 | Surgical AI 预备 + 论文复现 | v4.0 |
| Week 9–10 | 8.2 – 8.15 | Portfolio + 找导师 | — |
| Week 11–12 | 8.16 – 8.31 | 缓冲 + 入学准备 | — |

---

## Week 1（6.8 – 6.14）— 跑通 Pipeline

### 周目标
- 读懂 tensor shape / Dataset / DataLoader
- CinC 2017 真实数据训练，看到 loss 下降
- 第一个可复现的 GitHub baseline

### Day 1（6.8 周日）— Tensor 与 Shape
- [ ] `conda activate biosignal && python scripts/verify_env.py`
- [ ] `python train.py --dataset dummy --epochs 3`
- [ ] PyTorch 60min blitz 前两节（tensor 操作，边敲边练）
- [ ] 精读 `dataset.py`：trace shape 从文件 → `(1,1500)` → `(32,1,1500)`
- [ ] 填写 `notes/daily-log.md`
- [ ] `git add -A && git commit -m "day1: tensor ops and pipeline smoke test"`

**检验**：能回答 Conv1d 为什么输入是 `(B, C, T)`？

### Day 2（6.9 周一）— Dataset 深入
- [ ] 精读 `model.py`：画出 CNN forward 每层 shape 变化
- [ ] 自己手写一个最简 `ECGDataset`（空白 .py，不看项目代码）
- [ ] 对比你的手写版 vs 项目版，找差异
- [ ] commit + daily-log

**检验**：白纸画出数据从文件到 DataLoader 的 shape 链

### Day 3（6.10 周二）— 最简单 CNN
- [ ] 精读 `train.py`：标出 forward/loss/backward/step/zero_grad 五步
- [ ] 自己手写最简 train loop（空白文件，10 行以内）
- [ ] `python train.py --dataset dummy --epochs 1` 确认理解
- [ ] commit + daily-log

**检验**：train loop 五步能闭卷写出

### Day 4（6.11 周三）— 下载真实数据
- [ ] `bash scripts/download_cinc2017.sh`
- [ ] 用 wfdb 读一条记录，matplotlib 画波形
- [ ] `python train.py --dataset cinc2017 --epochs 20`
- [ ] commit + daily-log

**检验**：WandB 或终端里看到 loss 下降

### Day 5（6.12 周四）— Debug 日
- [ ] 过拟合测试：50 样本，100 epoch，acc 能否到 99%+
- [ ] 修 bug，记录到 `notes/errors-and-fixes.md`
- [ ] 完整训练集跑一轮，记录 val accuracy
- [ ] commit + daily-log

### Day 6–7（6.13–6.14 周五六）— 整理 Week 1 产出
- [ ] 整理 README（项目目的、数据来源、如何运行、初步结果）
- [ ] 画 confusion matrix（`visualize.ipynb` 或脚本）
- [ ] `git tag v0.1-baseline`
- [ ] Week 1 复盘：哪些懂了、哪些还不懂 → `notes/questions.md`

---

## Week 2（6.15 – 6.20）— CinC 2017 完整 Baseline

### 周目标
- 完整 train/eval loop 稳定运行
- 记录 baseline 数字（val acc、loss 曲线）
- README 含可复现的运行说明

| 天 | 任务 |
|----|------|
| Day 8 | 加 WandB 日志（`python train.py --dataset cinc2017 --wandb`） |
| Day 9 | 完善 config.yaml，所有超参数可配置 |
| Day 10 | train/val split 检查，确认无 data leakage |
| Day 11 | 完整 20 epoch 训练，保存 best checkpoint |
| Day 12–14 | README 完善 + confusion matrix + 初步结果分析 |

**Week 2 检验**：别人看你的 README 能复现 baseline

---

## Week 3–4（6.21 – 7.4）— 手写能力 + 工程化

### 周目标
- **关 AI**，空白文件手写 nn.Module CNN
- 手写 LSTM，做 CNN vs LSTM 对比
- EarlyStopping + checkpoint + 命令行切换模型

| 任务 | 要求 |
|------|------|
| 手写 ECGCNN（nn.Module） | 不看参考，空白 .py |
| 手写 ECGLSTM | 同上 |
| 工程化 train loop | EarlyStopping + ReduceLROnPlateau + save best |
| `--model cnn/lstm` | argparse 切换 |
| **终极考核** | 关 AI，35 分钟写 Dataset + CNN + train loop |

**阅读**：每天 30 分钟读 1 篇 ECG 论文 abstract + figures → `paper-notes.md`

**Tag**：`v2.0-lstm`

---

## Week 5–6（7.5 – 7.18）— 消融实验（最重要）

### 实验问题
> CNN 的 kernel_size 如何影响 ECG 分类准确率？

| kernel_size | seed 42 | seed 43 | seed 44 | mean±std |
|-------------|---------|---------|---------|----------|
| 3 | | | | |
| 5 | | | | |
| 7 | | | | |
| 15 | | | | |

- 写自动化脚本，12 组一键跑（云 GPU）
- 分析写进 README + `notes/experiment-log.md`
- 读 EndoNet 论文，200 字摘要

**Tag**：`v3.0-ablation`

---

## Week 7–8（7.19 – 8.1）— Surgical AI 预备

| 任务 | 交付 |
|------|------|
| 申请 Cholec80 | 确认邮件已发 |
| ffmpeg 视频解帧 + VideoFrameDataset | 代码 + commit |
| 手写 ResNet 残差块 | 写进 model.py |
| 读 Surgical AI survey | 标记子方向到 paper-notes |
| 复现 1 篇 ECG 论文 baseline | 结果 ±2% 以内 |

**Tag**：`v4.0-final`

---

## Week 9–10（8.2 – 8.15）— Portfolio + 找导师

| 任务 | 说明 |
|------|------|
| 写英文 Research Summary | 200–300 词 |
| 调研 CityU BME 导师 | 3–5 人名单 → `advisor-targets.md` |
| 每人读 1 篇近期 paper | 记笔记 |
| 发 cold email | 附 GitHub + Summary |
| 跟进回复 | 约 meeting |

---

## Week 11–12（8.16 – 8.31）— 缓冲 + 入学

- 跟进导师回复
- 再跑一次终极考核（关 AI 35 分钟）
- 了解选课、宿舍
- 补前面 weeks 遗漏项
- **不开始新方向**

---

## 每天固定习惯

| 频率 | 动作 | 时间 |
|------|------|------|
| 每天 | 编码/实验 | 2.5h |
| 每天 | 读论文 abstract + figures | 30min |
| 每天 | git commit ≥ 1 次 | 5min |
| 每天 | 填 daily-log（3 行） | 5min |
| 周日 | 回顾 commit + 更新 README | 30min |

---

## AI 使用纪律

| ✅ 可以 | ❌ 禁止 |
|---------|---------|
| 解释报错、概念 | 让 AI 写完整 Dataset/模型/训练循环后复制 |
| 你写完后请 AI review | Copilot 补全整个 forward 不读 |
| 论文段落解读 | 跑通就当自己的成果 |

**终极检验**：关 AI，35 分钟手写 Dataset + CNN + train loop

---

## 开学前达标检验

```
□ GitHub ecg-classification，tag v4.0-final
□ README 含消融实验完整分析
□ notes/ 有 5+ 论文笔记、3+ 实验记录
□ 关 AI 能 35 分钟手写完整 pipeline
□ 英文 Research Summary 完成
□ Cholec80 已申请
□ 给 3+ 位导师发过 cold email
□ EndoNet 读完并有笔记
```

完成 6/8 项 = 准备充分。

---

## 开学第一周（9 月）

| 天 | 动作 |
|----|------|
| Day 1–3 | 报到、选课（ML / Medical Image Analysis 优先） |
| Day 4–5 | 带 portfolio 联系/拜访目标导师 |
| Day 7 前 | 确定进 lab 或约到 meeting |
| 第二周 | 开始复现组内 baseline |
