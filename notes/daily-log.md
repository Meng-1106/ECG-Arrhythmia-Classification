# Daily log


## 2026-06-08（Day 1）

**Done**
- 确认方向：ECG → Surgical AI
- 环境验证通过（PyTorch 2.12 / MPS / wfdb）
- dummy训练跑通，loss稳定下降
- 路线A关闭，全力走路线B

**Stuck**
- 无

**Tomorrow**
- 精读dataset.py，回答4个shape问题
- Jupyter tensor练习（playground/day1_tensor.ipynb）
- 画shape链
- commit + tag

## 2026-06-09（Day 2）

**Done**
- 手写通关ECGCNN
- 精读LSTM参数（input_size/hidden_size/num_layers/bidirectional）
- 手写通关ECGLSTM

**Stuck**
- 无

**Tomorrow**
- 精读DataLoader
- 精读train.py（训练五步）




**Tomorrow**
Day 2：精读 model.py + 空白手写 ECGDataset

---

## 2026-06-10（Day 3）
**Done**
- 精读 dataset.py，回答shape问题
- 理解 per-sample z-score 归一化
**Stuck**
- 无
**Tomorrow**
- 手写最简CNN + train loop

## 2026-06-11（Day 4）
**Done**
- 下载 CinC 2017 真实数据
- 跑通 CNN 训练（val_acc ≈ 62.9%）
- debug device mismatch
**Stuck**
- 验证集出现 0.001 异常值（暂不处理）
**Tomorrow**
- 跑 LSTM 对比

## 2026-06-22（Day 5）
**Done**
- 手写 ECGLSTM forward（permute → LSTM → last step → fc）
- LSTM 训练跑通
- CNN vs LSTM 对比（62.02% vs 59.26%）
- 画 confusion matrix + 误分类波形
**Stuck**
- 无
**Tomorrow**
- Week 2 调参

## 2026-06-23（Day 6）
**Done**
- 100 epoch 验证收敛（63.48%）
- 加 CNN_Deep（3层，67.00%）
- 调学习率对比（1e-3 优于 1e-4）
- 类别分布分析
- WeightedSampler 实验（无效）
- 数据增强实验（无效）
**Stuck**
- 无
**Tomorrow**
- Week 3 — kernel_size 消融实验


## 2026-06-24（Day 7）

**Plan**
- Week 3 — kernel_size 消融实验（3, 5, 7, 15 × 3 seed）

**Done**
- 改 model.py：ECGCNN_Deep 加 kernel_size 参数
- 改 train.py：加 --kernel_size 参数
- 完整消融：kernel_size ∈ {3, 5, 7, 15, 31, 63, 127} × seed {42, 43, 44}
- 共 21 组实验
- 发现 kernel=63 是 sweet spot

**结果**
| kernel_size | 均值 |
|-------------|------|
| 3 | 64.71% |
| 5 | 67.70% |
| 7 | 68.68% |
| 15 | 71.44% |
| 31 | 74.95% |
| **63** | **75.42% 🏆** |
| 127 | 71.06% |

**最佳**：kernel=63, seed=44, **77.43%**（从 Week 2 涨了 10.4%）

**Stuck**
- 无

**Tomorrow**
- Week 4 — SE block 注意力机制

## 2026-06-25（Day 8）

**Plan**
- Week 4 — SE block 注意力机制

**Done**
- 手写 SEBlock 类
- 写 ECGCNN_Deep_SE（SE-3：3 层全加）
- 写 ECGCNN_Deep_SE1（SE-1：只加第 3 层）
- SE-1 vs SE-3 对比实验（SE-3 胜出）
- reduction 调参（4, 8, 16, 32），r=16 最优
- 3 seed 验证 SE-3 reduction=16

**结果**
| 实验 | 最佳 val_acc |
|------|-------------|
| Baseline（无 SE） | 75.42%（均值）|
| SE-1 | 71.22% |
| **SE-3 + reduction=16** | **76.55% / 75.79% 均值 ✅** |

**Stuck**
- 无

**Tomorrow**
- Week 5 — LSTM 调参

## 2026-06-26（Day 9）

**Plan**
- LSTM 调参

**Done**
- 给 train.py 加 --lr 参数
- 创建 ECGLSTM_CNN 类（Conv1d 前端 + LSTM）
- 给 train.py 加 --conv_channels 参数
- 问题：原始 ECGLSTM（bidirectional / unidirectional）均无法学习，停在 59.2%
- 加 CNN 前端后 LSTM 开始学习：Mac 上 best val_acc=71.40%（conv_channels=16, kernel=15）
- 服务器上复现时依然停在 59.2%，原因待排查
- 搭建 AutoDL 服务器（RTX 3090），代码和数据已上传

**Stuck**
- LSTM 在服务器上无法复现 71.40%，代码完全一致但结果不同

**Tomorrow**
- Day 10 — 手写 ResNet1D
EOF

---

## 2026-06-26（Day 10）

**Plan**
- 手写 ResNet1D → kernel 消融 → 3 seed 验证

**Done**
- 理解残差连接原理（梯度旁路）
- 手写 ResidualBlock1D 和 ResNet1D
- kernel_size 消融：5, 15, 31, 63（单 seed）
- kernel=15 最佳，3 seed 验证：81.42%, 83.24%, 83.59%，均值 **82.75%**
- 给 train.py 加 --seed 参数
- 开多终端同时跑多组实验

**结果**
| kernel_size | seed=42 | seed=43 | seed=44 | 均值 |
|-------------|---------|---------|---------|------|
| 5 | 76.20% | - | - | - |
| **15** | **81.42%** | **83.24%** | **83.59%** | **82.75%** |
| 31 | 78.60% | - | - | - |
| 63 | 75.44% | - | - | - |

**Stuck**
- 无

**Tomorrow**
- ResNet1D + SE block
EOF

---

## 2026-06-27（Day 11）

**Plan**
- ResNet1D + SE reduction 调参 → 3 seed 验证

**Done**
- 给 train.py 加 --reduction 参数
- 多终端同时跑 reduction=4/8/16/32（seed=42）
- reduction=4 最佳
- 3 seed 验证：均值 **82.94%**，最高 **84.29%**
- 清理多余 notebook 文件

**结果**
| 模型 | 均值 | 最高 |
|------|------|------|
| ResNet1D | 82.75% | 83.59% |
| ResNet1D_SE | **82.94%** | **84.29%** |

**Stuck**
- 无

**Tomorrow**
- visualize.py + README + Research Summary + git push
EOF


## 模板（后续天复制使用）

**Plan**
1.
2.
3.

**Done**

**Stuck**

**Tomorrow**