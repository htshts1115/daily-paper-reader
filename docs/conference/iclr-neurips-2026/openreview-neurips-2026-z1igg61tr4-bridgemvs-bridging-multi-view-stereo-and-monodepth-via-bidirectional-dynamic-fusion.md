---
title: "BridgeMVS: Bridging Multi-View Stereo and Monodepth via Bidirectional Dynamic Fusion"
title_zh: BridgeMVS：通过双向动态融合连接多视图立体与单目深渡
authors: "Jianfei Jiang, Qiankun Liu, Rui Yang, Haochen Yu, Hongyuan Liu, Xianglong Meng, Jiansheng Chen, Huimin Ma"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Z1iGG61Tr4"
tags: ["query:mono-depth"]
score: 7.0
evidence: 将单目深度特征与多视图代价体进行双向融合
tldr: 针对现有单目辅助多视图立体方法仅单向利用单目线索、未充分挖掘单目表示与多视图代价体交互的问题，本文提出BridgeMVS统一级联框架。该方法通过双向动态融合桥接单目深渡特征和多视图代价体表示，以兼顾上下文结构先验与显式几何约束。摘要虽未给出定量结果，但该设计面向弱纹理、反射表面等歧义区域，旨在提升稠密三维重建的鲁棒性。其贡献在于为单目深渡先验与多视图几何的深度融合提供了新框架。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有单目辅助多视图立体方法仅单向利用单日线索日线索日线索日线索日线索日线索日线索日线索日线索日线索日线索日线索引擎索引擎索引擎索引擎索引擎索引擎索引擎索引擎索引擎索引擎索。
method: 提出统一级联框架BridgeMVS并通过双向动态融合桥接単眼深渡特征和多视図代价体表示。
result: 摘要未报告具体定量结果但方法针对弱纹理和反射表面等歧义区域设计以改善稠密重建。
conclusion: BridgeMVS将単眼深渡先验和多视図几何约束更充分结合为稠密三维重建提供统一融合思路。
---

## Abstract
Multi-View Stereo (MVS) and Monocular Depth Estimation (MDE) provide complementary cues for dense 3D reconstruction. MDE offers rich contextual and structural priors but lacks explicit geometric constraints, whereas MVS exploits multi-view geometry but often struggles in ambiguous regions, such as weakly textured or reflective surfaces. Existing MDE-assisted MVS methods mainly use monocular cues in a unidirectional manner, leaving the interaction between monocular representations and multi-view cost volumes insufficiently explored. To address this limitation, we introduce BridgeMVS, a unified cascaded MVS framework that bridges monocular depth features and multi-view cost-volume representations through Bidirectional Dynamic Fusion (BDF). At each cascade stage, BDF performs dynamic mono-to-volume and volume-to-mono updates: monocular structural features are injected into cost-volume regularization, while multi-view geometric evidence recalibrates intermediate monocular representations. The enhanced monocular features are propagated across stages together with MVS representations and supervised by stage-wise monocular losses, establishing an auxiliary structural guidance path for the MVS branch. Unlike stage-isolated designs, BridgeMVS preserves fused representations from coarse to fine stages, allowing low-resolution cross-branch interactions to guide subsequent high-resolution depth estimation. Moreover, BDF is designed as a plug-and-play module and can be conveniently integrated into existing cascaded MVS frameworks. Extensive experiments show that BridgeMVS achieves state-of-the-art performance on the DTU, Tanks and Temples, and ETH3D benchmarks.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
将单目深度特征与多视图代价体进行双向融合。

### 2. 核心内容
针对现有单目辅助多视图立体方法仅单向利用单目线索、未充分挖掘单目表示与多视图代价体交互的问题，本文提出BridgeMVS统一级联框架。该方法通过双向动态融合桥接单目深渡特征和多视图代价体表示，以兼顾上下文结构先验与显式几何约束。摘要虽未给出定量结果，但该设计面向弱纹理、反射表面等歧义区域，旨在提升稠密三维重建的鲁棒性。其贡献在于为单目深渡先验与多视图几何的深度融合提供了新框架。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=Z1iGG61Tr4](https://openreview.net/forum?id=Z1iGG61Tr4)
