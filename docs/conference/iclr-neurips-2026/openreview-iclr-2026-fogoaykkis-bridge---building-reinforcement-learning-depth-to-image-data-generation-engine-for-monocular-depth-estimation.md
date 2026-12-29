---
title: BRIDGE - Building Reinforcement-Learning Depth-to-Image Data Generation Engine for Monocular Depth Estimation
title_zh: BRIDGE：面向单目深度估计的强化学习深度到图像数据生成引擎
authors: "Dingning Liu, Haoyu Guo, Jingyi Zhou, Tong He"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=FOgOAyKkIs"
tags: ["query:mono-depth"]
score: 9.0
evidence: 面向单目深度估计训练的强化学习深度到图像数据生成引擎
tldr: 单目深度估计长期受制于高质量数据规模与质量的不足，限制了模型在真实场景中的鲁棒性。本文提出BRIDGE，一种基于强化学习优化的深度到图像生成框架，可从多样源深度图合成超过两千万张几何准确的RGB图像及其对应真值深度，并采用教师伪标签与真值深度混合监督训练深度模型。实验显示该数据生成与训练范式带来了显著的性能突破与更强的泛化能力，为可扩展的单目深度数据构建提供了新路径。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目深度估计受限于高质量深度数据的稀缺与质量不足，导致模型鲁棒性难以提升。
method: 提出BRIDGE强化学习优化的深度到图像生成框架，合成两千万余张几何准确的RGB-深度成对数据，并以教师伪标签与真值混合监督训练深度模型。
result: 该数据生成与训练范式大幅扩展了训练数据规模，使深度估计模型取得显著性能突破并提升鲁棒性。
conclusion: 表明以强化学习可控生成几何一致的成对数据可有效缓解单目深度估计的数据瓶颈。
---

## Abstract
Monocular Depth Estimation (MDE) is a foundational task for computer vision. Traditional methods are limited by data scarcity and quality, hindering their robustness. To overcome this, we propose BRIDGE, an RL-optimized depth-to-image (D2I) generation framework that synthesizes over 20M realistic and geometrically accurate RGB images, each intrinsically paired with its ground truth depth, from diverse source depth maps. Then we train our depth estimation model on this dataset, employing a hybrid supervision strategy that integrates teacher pseudo-labels with ground truth depth for comprehensive and robust training. This innovative data generation and training paradigm enables BRIDGE to achieve breakthroughs in scale and domain diversity, consistently outperforming existing state-of-the-art approaches quantitatively and in complex scene detail capture, thereby fostering general and robust depth features.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向单目深度估计训练的强化学习深度到图像数据生成引擎。

### 2. 核心内容
单目深度估计长期受制于高质量数据规模与质量的不足，限制了模型在真实场景中的鲁棒性。本文提出BRIDGE，一种基于强化学习优化的深度到图像生成框架，可从多样源深度图合成超过两千万张几何准确的RGB图像及其对应真值深度，并采用教师伪标签与真值深度混合监督训练深度模型。实验显示该数据生成与训练范式带来了显著的性能突破与更强的泛化能力，为可扩展的单目深度数据构建提供了新路径。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=FOgOAyKkIs](https://openreview.net/forum?id=FOgOAyKkIs)
