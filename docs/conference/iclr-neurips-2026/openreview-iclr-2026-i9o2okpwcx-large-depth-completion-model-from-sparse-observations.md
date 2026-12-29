---
title: Large Depth Completion Model from Sparse Observations
title_zh: 面向稀疏观测的大规模深度补全模型
authors: "Zhu Yu, zhengyi zhao, Runmin Zhang, Lingteng Qiu, Kejie Qiu, Yisheng He, Siyu Zhu, Zilong Dong, Si-Yuan Cao, Hui-liang Shen"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=I9o2OkPwCX"
tags: ["query:mono-depth"]
score: 9.0
evidence: 利用单目基础模型，从稀疏观测进行单视图度量深度估计
tldr: 单视图度量深度估计在仅有稀疏观测时难以获得稠密且尺度准确的深度。本文提出大规模深度补全模型 LDCM，采用简洁的 Transformer 框架，利用现有单目基础模型提升稀疏输入质量，并引入泊松初始化与重设训练目标以增强几何结构与度量一致性。实验表明其在多数据集和多种稀疏观测下优于现有方法，为稀疏引导的度量深度估计提供了鲁棒方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 稀疏观测条件下单视图度量深度估计难以兼顾稠密性与度量准确性。
method: 提出 Transformer 框架 LDCM，结合单目基础模型、泊松初始化与新训练目标。
result: 在多个数据集与多种稀疏观测设置下优于现有方法。
conclusion: 该模型为稀疏观测下的度量深度补全提供了简单而鲁棒的方案。
---

## Abstract
This work presents the Large Depth Completion Model (LDCM), a simple, effective, and robust framework for single-view metric depth estimation with sparse observations. Without relying on complex architectural designs, LDCM generates metric-accurate dense depth maps use a transformer. It outperforms existing approaches across diverse datasets and sparse observations. We achieve this from two key perspectives: (1) leveraging existing monocular foundation models to improve the quality of sparse depth inputs, and (2) reformulating training objectives to better capture geometric structure and metric consistency. Specifically, a Poisson-based depth initialization strategy is firstly introduced to generate a uniform coarse dense depth map from diverse sparse observations, providing a strong structural prior for the network. Regarding the training objective, we replace the conventional depth head with a point map head that regresses per-pixel 3D coordinates in camera space, enabling the model to directly learn the underlying 3D scene structure instead of performing pixel-wise depth map restoration. Moreover, this design eliminates the need for camera intrinsic parameters, allowing LDCM to naturally produce metric-scaled 3D point maps. Extensive experiments demonstrate that LDCM consistently outperforms state-of-the-art methods across multiple benchmarks and varying sparsity levels in both depth completion and point map estimation, showcasing its effectiveness and strong generalization to unseen data distributions. Code and models are publicly available at \href{https://pkqbajng.github.io/ldcm/}{pkqbajng.github.io/ldcm/}.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用单目基础模型，从稀疏观测进行单视图度量深度估计。

### 2. 核心内容
单视图度量深度估计在仅有稀疏观测时难以获得稠密且尺度准确的深度。本文提出大规模深度补全模型 LDCM，采用简洁的 Transformer 框架，利用现有单目基础模型提升稀疏输入质量，并引入泊松初始化与重设训练目标以增强几何结构与度量一致性。实验表明其在多数据集和多种稀疏观测下优于现有方法，为稀疏引导的度量深度估计提供了鲁棒方案。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=I9o2OkPwCX](https://openreview.net/forum?id=I9o2OkPwCX)
