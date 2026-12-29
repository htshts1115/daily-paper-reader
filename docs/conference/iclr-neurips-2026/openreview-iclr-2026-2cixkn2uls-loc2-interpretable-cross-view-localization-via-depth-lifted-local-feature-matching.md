---
title: "Loc$^{2}$: Interpretable Cross-View Localization via Depth-Lifted Local Feature Matching"
title_zh: Loc²：基于深度提升局部特征匹配的可解释跨视角定位
authors: "Zimin Xia, Chenghao Xu, Alexandre Alahi"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=2ciXKn2UlS"
tags: ["query:mono-depth"]
score: 4.0
evidence: 利用单目深度预测将地面特征提升至俯视空间以完成跨视角定位
tldr: 现有跨视角定位方法依赖全局描述子或鸟瞰变换，可解释性与细粒度匹配不足。本文提出 Loc²，直接学习地面与航拍图像平面的局部对应关系，并用单目深度预测将匹配点提升到俯视空间，再通过尺度感知的 Procrustes 对齐估计相机位姿。该方法轻量且端到端可训练，表明单目深度可作为通用几何桥梁服务于定位任务。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有跨视角定位依赖全局描述子或鸟瞰变换，缺少可解释的细粒度对应。
method: 学习地空局部特征匹配，用单目深度提升到俯视空间后做尺度感知对齐。
result: 方法轻量、端到端可训练，可估计相机旋转、平移与相对深度尺度。
conclusion: 单目深度预测可作为跨视角定位中的有效几何桥梁。
---

## Abstract
We propose an accurate and interpretable fine-grained cross-view localization method that estimates the 3 Degrees of Freedom (DoF) pose of a ground-level image by matching its local features with a reference aerial image. Unlike prior approaches that rely on global descriptors or bird’s-eye-view (BEV) transformations, our method directly learns ground–aerial image-plane correspondences using weak supervision from camera poses. The matched ground points are lifted into BEV space with monocular depth predictions, and scale-aware Procrustes alignment is then applied to estimate camera rotation, translation, and optionally the scale between relative depth and the aerial metric space. This formulation is lightweight, end-to-end trainable, and requires no pixel-level annotations. Experiments show state-of-the-art accuracy in challenging scenarios such as cross-area testing and unknown orientation. Furthermore, our method offers strong interpretability: correspondence quality directly reflects localization accuracy and enables outlier rejection via RANSAC, while overlaying the re-scaled ground layout on the aerial image provides an intuitive visual cue of localization performance.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用单目深度预测将地面特征提升至俯视空间以完成跨视角定位。

### 2. 核心内容
现有跨视角定位方法依赖全局描述子或鸟瞰变换，可解释性与细粒度匹配不足。本文提出 Loc²，直接学习地面与航拍图像平面的局部对应关系，并用单目深度预测将匹配点提升到俯视空间，再通过尺度感知的 Procrustes 对齐估计相机位姿。该方法轻量且端到端可训练，表明单目深度可作为通用几何桥梁服务于定位任务。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=2ciXKn2UlS](https://openreview.net/forum?id=2ciXKn2UlS)
