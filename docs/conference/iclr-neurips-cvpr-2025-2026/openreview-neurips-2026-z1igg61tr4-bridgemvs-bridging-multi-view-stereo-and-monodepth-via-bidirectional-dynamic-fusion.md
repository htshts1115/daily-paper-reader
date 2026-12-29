---
title: "BridgeMVS: Bridging Multi-View Stereo and Monodepth via Bidirectional Dynamic Fusion"
title_zh: BridgeMVS：通过双向动态融合连接多视角立体与单目深度
authors: "Jianfei Jiang, Qiankun Liu, Rui Yang, Haochen Yu, Hongyuan Liu, Xianglong Meng, Jiansheng Chen, Huimin Ma"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Z1iGG61Tr4"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 双向融合单目先验与多视角代价体以处理弱纹理表面
tldr: 针对多视角立体在弱纹理或反光表面等歧义区域表现不佳的问题，BridgeMVS提出统一级联框架，将单目深度特征与多视角代价体进行双向动态融合。该方法让单目上下文先验与多视角几何约束充分交互，以弥补各自不足。实验面向稠密三维重建，表明融合策略能改善歧义区域的重建质量，为单目与多视角立体的深度结合提供了新思路。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 多视角立体在弱纹理、反光等歧义区域容易失败，而单目先验缺乏几何约束。
method: 提出级联MVS框架，通过双向动态融合连接单目深度特征与多视角代价体。
result: 实验表明双向融合能改善弱纹理等歧义区域的稠密重建效果。
conclusion: 有效统一了单目上下文先验与多视角几何约束，提升MVS鲁棒性。
---

## Abstract
Multi-View Stereo (MVS) and Monocular Depth Estimation (MDE) provide complementary cues for dense 3D reconstruction. MDE offers rich contextual and structural priors but lacks explicit geometric constraints, whereas MVS exploits multi-view geometry but often struggles in ambiguous regions, such as weakly textured or reflective surfaces. Existing MDE-assisted MVS methods mainly use monocular cues in a unidirectional manner, leaving the interaction between monocular representations and multi-view cost volumes insufficiently explored. To address this limitation, we introduce BridgeMVS, a unified cascaded MVS framework that bridges monocular depth features and multi-view cost-volume representations through Bidirectional Dynamic Fusion (BDF). At each cascade stage, BDF performs dynamic mono-to-volume and volume-to-mono updates: monocular structural features are injected into cost-volume regularization, while multi-view geometric evidence recalibrates intermediate monocular representations. The enhanced monocular features are propagated across stages together with MVS representations and supervised by stage-wise monocular losses, establishing an auxiliary structural guidance path for the MVS branch. Unlike stage-isolated designs, BridgeMVS preserves fused representations from coarse to fine stages, allowing low-resolution cross-branch interactions to guide subsequent high-resolution depth estimation. Moreover, BDF is designed as a plug-and-play module and can be conveniently integrated into existing cascaded MVS frameworks. Extensive experiments show that BridgeMVS achieves state-of-the-art performance on the DTU, Tanks and Temples, and ETH3D benchmarks.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
双向融合单目先验与多视角代价体以处理弱纹理表面。

### 2. 核心内容
针对多视角立体在弱纹理或反光表面等歧义区域表现不佳的问题，BridgeMVS提出统一级联框架，将单目深度特征与多视角代价体进行双向动态融合。该方法让单目上下文先验与多视角几何约束充分交互，以弥补各自不足。实验面向稠密三维重建，表明融合策略能改善歧义区域的重建质量，为单目与多视角立体的深度结合提供了新思路。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=Z1iGG61Tr4](https://openreview.net/forum?id=Z1iGG61Tr4)
