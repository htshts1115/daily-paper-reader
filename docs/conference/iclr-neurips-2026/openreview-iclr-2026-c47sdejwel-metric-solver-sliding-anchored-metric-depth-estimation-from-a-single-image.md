---
title: "Metric-Solver: Sliding Anchored Metric Depth Estimation from a Single Image"
title_zh: Metric-Solver：基于滑动锚点的单图像度量深度估计
authors: "Tao Wen, Jiepeng Wang, Yabo Chen, Shugong Xu, Chi Zhang, Xuelong Li"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=C47sdEjWEL"
tags: ["query:mono-depth"]
score: 9.0
evidence: 基于滑动锚点的单图像度量深度估计，自适应不同场景尺度
tldr: 单图像度量深度估计受室内外场景尺度差异影响，难以兼顾精度与泛化性。本文提出 Metric-Solver，采用滑动锚点表示，以参考深度作为锚点将场景深度分解为归一化的近场深度与向零衰减的远场深度，从而动态适应不同场景尺度。该方法为跨室内外环境的通用度量深度估计提供了新的建模范式。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 室内外场景深度尺度差异大，单图像度量深度估计难以同时保证精度与泛化。
method: 提出滑动锚点表示，用参考深度将场景分解为归一化近场与衰减远场深度。
result: 方法能够动态适应不同场景尺度，提升度量深度估计的泛化性。
conclusion: 锚点式表示是解决跨场景尺度度量深度估计的有效途径。
---

## Abstract
Accurate and generalizable metric depth estimation is crucial for various computer vision applications but remains challenging due to the diverse depth scales encountered in indoor and outdoor environments. In this paper, we introduce Metric-Solver, a novel sliding anchor-based metric depth estimation method that dynamically adapts to varying scene scales.
Our approach leverages an anchor-based representation, where a reference depth serves as an anchor to separate and normalize the scene depth into two components: scaled near-field depth and tapered far-field depth. The anchor acts as a normalization factor, enabling the near-field depth to be normalized within a consistent range while mapping far-field depth smoothly toward zero. Through this approach, any depth from zero to infinity in the scene can be represented within a unified representation, effectively eliminating the need to manually account for scene scale variations.
More importantly, for the same scene, the anchor can slide along the depth axis, dynamically adjusting to different depth scales. A smaller anchor provides higher resolution in the near-field, improving depth precision for closer objects while a larger anchor improves depth estimation in far regions. 
This adaptability enables the model to handle depth predictions at varying distances and ensure strong generalization across datasets. 
Our design enables a unified and adaptive depth representation across diverse environments. Extensive experiments demonstrate that Metric-Solver outperforms existing methods in both accuracy and cross-dataset generalization.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于滑动锚点的单图像度量深度估计，自适应不同场景尺度。

### 2. 核心内容
单图像度量深度估计受室内外场景尺度差异影响，难以兼顾精度与泛化性。本文提出 Metric-Solver，采用滑动锚点表示，以参考深度作为锚点将场景深度分解为归一化的近场深度与向零衰减的远场深度，从而动态适应不同场景尺度。该方法为跨室内外环境的通用度量深度估计提供了新的建模范式。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=C47sdEjWEL](https://openreview.net/forum?id=C47sdEjWEL)
