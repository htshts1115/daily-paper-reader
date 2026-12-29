---
title: Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement
title_zh: 基于自引导稀疏体细化的细粒度单目几何估计
authors: "Lingyu Kong, Ruicheng Li, Ruicheng Wang, Sicheng Xu, Chengtang Yao, Jianfeng Xiang, Jiaolong Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=BRrUZAHdaI"
tags: ["query:mono-depth"]
score: 8.0
evidence: 面向细薄结构等细粒度细节的单目几何估计细化
tldr: 现有单目几何估计模型虽在多样场景上表现良好，但在薄结构和细小物体等局部细节上仍存在明显三维失真，其根源是多数模型在二维参数化中解码几何，特征交互由图像平面邻近性而非真实三维关系决定。为此，本文提出自引导稀疏体三维细化方法，在三维空间中对局部几何进行精细修正，以缓解细薄与细长结构被过度平滑的问题。该工作针对细结构与手持小物体等细粒度几何建模具有直接参考价值。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 当前单目几何模型多在二维参数化下解码三维结构，特征交互受图像平面邻近性支配，导致薄结构和细小物体等细节几何被过度平滑。
method: 提出自引导稀疏体三维细化方法，在三维空间中用稀疏体表示对局部几何进行精细修正，以恢复细薄与细长结构的真实空间关系。
result: 方法针对薄结构和细小物体的局部三维畸变进行细化，改善细粒度几何细节的保真度，缓解既有模型的过度平滑现象。
conclusion: 在三维空间而非图像平面进行细化是提升单目几何估计细节质量的有效途径，对细结构场景深度建模有借鉴意义。
---

## Abstract
Monocular geometry estimation has recently achieved impressive performance across diverse scenes. However, state-of-the-art models still face notable distortion in local 3D structure, especially in fine details, like thin structure and small objects. We attribute this limitation to an architectural mismatch: most current models decode 3D geometry within a 2D parameterization, where feature interactions are governed by image-plane proximity rather than true 3D spatial relationships. This inadvertently mixes features from geometrically distant surfaces, resulting in over-smoothed geometry particularly around thin or elongated structure. In this paper, we propose a fine-detail monocular geometry estimation with Self-Guided Sparse 3D Refinement (SSR) that lifts monocular geometry modeling from 2D image space to 3D space for high-fidelity metric-scale point map. Our model lifts the coarse point map from a foundation base model onto a sparse voxel shell and refines it via SSR. The SSR employs sparse convolutions that aggregate features based on 3D spatial locality, avoiding feature mixing across depth discontinuities. Extensive experiments on diverse datasets demonstrate that our method significantly outperforms existing approaches in recovering fine detailed 3D geometry across both quantitative metrics and qualitative visualizations.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向细薄结构等细粒度细节的单目几何估计细化。

### 2. 核心内容
现有单目几何估计模型虽在多样场景上表现良好，但在薄结构和细小物体等局部细节上仍存在明显三维失真，其根源是多数模型在二维参数化中解码几何，特征交互由图像平面邻近性而非真实三维关系决定。为此，本文提出自引导稀疏体三维细化方法，在三维空间中对局部几何进行精细修正，以缓解细薄与细长结构被过度平滑的问题。该工作针对细结构与手持小物体等细粒度几何建模具有直接参考价值。

### 3. 对应检索需求
monocular depth estimation for thin structures transparent objects and handheld objects。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=BRrUZAHdaI](https://openreview.net/forum?id=BRrUZAHdaI)
