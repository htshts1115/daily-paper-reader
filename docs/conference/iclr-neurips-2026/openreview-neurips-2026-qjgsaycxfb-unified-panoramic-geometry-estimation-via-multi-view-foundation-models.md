---
title: Unified Panoramic Geometry Estimation via Multi-View Foundation Models
title_zh: 基于多视图基础模型的统一全景几何估计
authors: "Vukasin Bozic, Isidora Slavkovic, Dominik Narnhofer, Nando Metzger, Denis Rozumny, Konrad Schindler, Nikolai Kalischek"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=qjgSaycXfb"
tags: ["query:mono-depth"]
score: 7.0
evidence: 将三维基础模型扩展到全景域，预测尺度不变深度与度量深度
tldr: 现有三维重建基础模型主要面向透视图像，单张全景图的完整场景几何恢复仍缺乏统一方案。本文提出 PaGeR 框架，将预训练的透视三维重建 Transformer 迁移到全景域，构建可同时预测尺度不变深度、度量深度、天空掩码与表面法线的统一模型。该工作拓展了深度基础模型的适用成像形式，为单张全景图恢复完整三百六十度场景结构提供了可行路径。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 透视图像几何估计已较成熟，但全景图的统一三维几何恢复仍缺少高性能模型。
method: 将预训练透视三维重建 Transformer 改造为统一全景模型，联合预测多类几何量。
result: 模型可同时输出尺度不变深度、度量深度、天空掩码与表面信息。
conclusion: 该框架把深度与几何基础模型能力扩展至全景成像域。
---

## Abstract
Geometry estimation from perspective images has greatly advanced, maturing to the point where off-the-shelf foundation models are able to reconstruct 3D scene structure not only from multi-view imagery, but even from a single view. A natural extension is 3D reconstruction from panoramas, with the exciting prospect of recovering a full $360^\circ$ scene from a single panoramic image. In this work, we introduce PaGeR (Panoramic Geometry Reconstruction), a framework to lift powerful 3D foundation models, designed for perspective imagery, to the panorama domain. Our strategy is to start from a pretrained transformer for 3D reconstruction and turn it into a unified high-performance model that predicts scale-invariant depth, metric depth, sky masks and surface normals from both perspective and omnidirectional images, a single forward pass. By keeping  architectural changes to a minimum and mixing perspective and panoramic images during training, Pager retains the rich 3D prior of the underlying foundation model while learning to also estimate geometrically consistent $360^\circ$ scenes from single panoramas. We extensively test our method in both indoor and outddor environments and find that it delivers state-of-the-art performance and excellent zero-shot performance across a wide range of scenes.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
将三维基础模型扩展到全景域，预测尺度不变深度与度量深度。

### 2. 核心内容
现有三维重建基础模型主要面向透视图像，单张全景图的完整场景几何恢复仍缺乏统一方案。本文提出 PaGeR 框架，将预训练的透视三维重建 Transformer 迁移到全景域，构建可同时预测尺度不变深度、度量深度、天空掩码与表面法线的统一模型。该工作拓展了深度基础模型的适用成像形式，为单张全景图恢复完整三百六十度场景结构提供了可行路径。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=qjgSaycXfb](https://openreview.net/forum?id=qjgSaycXfb)
