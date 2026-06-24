# ECG 项目优化计划 v2.0（12 周版）

> 基于实际进度（Day 4 完成）重新编排
> 每日可用：4h
> 目标：2026年9月入学 CityU BME 前完成可展示的 GitHub Portfolio

---

## 实际进度锚点

| 项目 | 状态 |
|------|------|
| CNN 跑通，val_acc=62.9% | ✅ |
| LSTM 模型手写完成 | ✅ |
| LSTM 训练跑通 | ❌ |
| 0.001 异常值问题 | 暂时不管 |
| Cholec80 申请 | ❌ |

---

## Week 1（6.14 — 6.20）— 收尾 baseline + LSTM 对比

### Day 5 — 跑通 LSTM

**任务**：
1. 纸笔手推 LSTM shape 链（10min）
2. `python train.py --model lstm --epochs 50`
3. 记录 train_loss / val_acc / 收敛速度
4. 跑 1 个变体（调 hidden_size 或 lr）

**Plan B**：
- 如果 LSTM 报错 → 检查 device / shape / permute
- 如果 LSTM < CNN → 记录，改调 lr=1e-3→1e-4 再跑一次

**验收**：experiment-log 有 CNN vs LSTM 对比

---

### Day 6 — 可视化

**任务**：
1. 写 visualize.py（加载 best checkpoint）
2. 画 confusion matrix（4x4）
3. 打印 per-class precision / recall / F1
4. 画几条正确/错误分类的波形

---

### Day 7 — 复盘 + 打 tag

**任务**：
1. git tag v0.1-cnn-baseline && v0.2-lstm-baseline
2. 填写 experiment-log（Week 1 复盘）
3. 更新 README

---

## Week 2（6.21 — 6.27）— 调参 + 找上限

### Day 8 — 验证收敛
- `python train.py --model cnn --epochs 100`
- 看 val_acc 曲线是否还在涨

### Day 9 — 加模型容量
- 写 ECGCNN_Deep（3 层 conv）
- 跟原版对比

### Day 10 — 调学习率
- lr=1e-3 vs 1e-4 各跑一次

### Day 11 — 类别不均衡
- 打印每类样本数，必要加 class_weight

### Day 12 — 数据增强
- 在 dataset.py 加随机缩放 / 噪声 / 平移

### Day 13-14 — Week 2 复盘
- 突破 65% 就记录最佳配置
- 卡在 62-65% 就接受上限，Week 3 转消融

---

## Week 3（6.28 — 7.04）— 消融实验（kernel_size）

| kernel_size | seed 42 | seed 43 | seed 44 |
|-------------|---------|---------|---------|
| 3 | | | |
| 5 | | | |
| 7 | | | |
| 15 | | | |

共 12 组。Plan B：差异 < 1% 则结论 "kernel_size 不敏感" 本身也是发现。

---

## Week 4（7.05 — 7.11）— 注意力机制

- CNN + SE block vs 原始 CNN
- LSTM + Attention vs 原始 LSTM

---

## Week 5（7.12 — 7.18）— LSTM+Attention / 极小 Transformer

---

## Week 6（7.19 — 7.25）— 手写 ResNet1D

---

## Week 7（7.26 — 8.01）— Surgical AI 论文周（读 2-3 篇 survey）

---

## Week 8（8.02 — 8.08）— 视频解帧 pipeline（Cholec80 到了就做）

---

## Week 9（8.09 — 8.15）— Research Summary + 找导师

---

## Week 10（8.16 — 8.22）— 补坑 + 入学准备

---

## 风险清单

| 风险 | 概率 | 应对 |
|------|------|------|
| 62.9% 怎么都涨不动 | 高 | Week 3 直接做消融 |
| LSTM 不如 CNN | 中 | 记录，结论正常 |
| Cholec80 审批卡住 | 中 | 现在申请，备选其他视频 |
| 导师不回邮件 | 高 | 多发，跟进度不等 |
| 时间不够 | 中 | Week 10 是补坑周 |

---

## 每天固定节奏（4h）

| 时段 | 内容 |
|------|------|
| 第 1 小时 | 跑实验 / 写代码 |
| 第 2 小时 | 分析结果 + 写 experiment-log |
| 第 3 小时 | 读代码 / 改模型 |
| 第 4 小时 | git + 复盘 + 计划明天 |

---

## AI 使用纪律

✅ 解释报错、概念；你写完后 review
❌ AI 写完整代码后复制；Copilot 补全 forward 不读

**终极检验（Week 10）**：关 AI，35 分钟手写 Dataset + CNN + train loop
