---
title: "Depth Anything 3: Recovering the Visual Space from Any Views"
title_zh: Depth Anything 3：从任意视角恢复视觉空间
authors: "Haotong Lin, Sili Chen, Jun Hao Liew, Donny Y. Chen, Zhenyu Li, Yang Zhao, Sida Peng, Hengkai Guo, Xiaowei Zhou, Guang Shi, Jiashi Feng, Bingyi Kang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=yirunib8l8"
tags: ["query:mono-depth"]
score: 10.0
evidence: 提出Depth Anything 3，从任意视角预测空间一致几何
tldr: 现有视觉几何模型常需复杂多任务设计与相机位姿假设，难以从任意数量视角恢复空间一致结构。本文提出Depth Anything 3，采用单一普通Transformer骨干和统一的深度射线预测目标，并通过教师学生训练提升细节与泛化。模型在无需已知相机位姿的任意视角输入下预测空间一致几何，在相机位姿估计、任意视角几何和视觉渲染基准上取得最优结果。该工作以极简建模统一视觉空间恢复，延续并拓展了Depth Anything系列。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有视觉几何模型依赖复杂多任务设计和位姿假设，难以从任意视角恢复空间一致结构。
method: 提出Depth Anything 3，以普通Transformer骨干和统一深度射线目标，结合教师学生训练预测任意视角几何。
result: 在相机位姿估计、任意视角几何和视觉渲染新基准上均取得最先进结果。
conclusion: 以极简建模实现空间一致视觉几何恢复，并拓展Depth Anything系列到任意视角。
---

## Abstract
We present Depth Anything 3 (DA3), a model that predicts spatially consistent geometry from an arbitrary number of visual inputs, with or without known camera poses. 
In pursuit of minimal modeling, DA3 yields two key insights:
a single plain transformer (e.g., vanilla DINOv2 encoder) is sufficient as a backbone without architectural specialization, and a singular depth-ray prediction target obviates the need for complex multi-task learning. Through our teacher-student training paradigm, the model achieves a level of detail and generalization on par with Depth Anything 2 (DA2).
We establish a new visual geometry benchmark covering camera pose estimation, any-view geometry and visual rendering. On this benchmark, DA3 sets a new state-of-the-art across all tasks, surpassing prior SOTA VGGT by an average of 35.7\% in camera pose accuracy and 23.6\% in geometric accuracy. Moreover, it outperforms DA2 in monocular depth estimation. All models are trained exclusively on public academic datasets.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
提出Depth Anything 3，从任意视角预测空间一致几何。

### 2. 核心内容
现有视觉几何模型常需复杂多任务设计与相机位姿假设，难以从任意数量视角恢复空间一致结构。本文提出Depth Anything 3，采用单一普通Transformer骨干和统一的深度射线预测目标，并通过教师学生训练提升细节与泛化。模型在无需已知相机位姿的任意视角输入下预测空间一致几何，在相机位姿估计、任意视角几何和视觉渲染基准上取得最优结果。该工作以极简建模统一视觉空间恢复，延续并拓展了Depth Anything系列。

### 3. 对应检索需求
Depth Anything model。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=yirunib8l8](https://openreview.net/forum?id=yirunib8l8)
