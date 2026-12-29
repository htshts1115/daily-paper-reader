---
title: "Beyond 2D Representation: Learning 3D Scene Field for Robust Monocular Depth Estimation"
title_zh: 超越二维表示：学习三维场景场以实现鲁棒单目深度估计
authors: "Haifeng Wu, Shuhang Gu, Lixin Duan, Wen Li"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=gINO3tfVEP"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 面向遮挡与弱纹理的单目深度，非双目双摄
tldr: 针对单目深度估计在反射、阴影遮挡和低纹理区域容易产生不连续或不完整深度图的问题，论文提出基于三维场景场表示的自监督框架，以更强的三维表征替代仅依赖前视二维特征的做法。该框架通过建模场景的三维结构来缓解复杂物理因素造成的深度歧义。实验表明该表示能提升复杂真实场景下的深度鲁棒性。其价值在于为遮挡和弱纹理深度估计提供可迁移思路，但设定仍是单目而非双摄小基线双目。
source: ICLR-2025-Rejected-Public
selection_source: conference_retrieval
motivation: 单目深度在反射、遮挡和弱纹理处易失效，需要更强三维表示。
method: 提出基于三维场景场的自监督单目深度估计框架。
result: 在复杂真实场景中提升深度连续性、完整性和鲁棒性。
conclusion: 三维场景场有助于处理遮挡弱纹理，但不直接解决双摄小基线问题。
---

## Abstract
Monocular depth estimation has been extensively studied over the past few decades, yet achieving robust depth estimation in real-world scenes remains a challenge, particularly in the presence of reflections, shadow occlusions, and low-texture regions. Existing methods typically rely on extracting front-view 2D features for depth estimation, which often fail to capture those complex physical factors present in real-world scenes, leading to discontinuous, incomplete, or inconsistent depth maps. To address these issues, we turn to learning a more powerful 3D representation for robust monocular depth estimation, and propose a novel self-supervised monocular depth estimation framework based on the Three-dimensional Scene Field  representation, or TSF-Depth for short. Specifically, we build our TSF-Depth framework upon an encoder-decoder architecture. The encoder extracts scene features from the input 2D image, and subsequently reshapes it as a tri-plane feature field by incorporating scene prior encoding. This tri-plane feature field is designed to implicitly model the structure and appearance of the continuous 3D scene. We then estimate a high-quality depth map from the tri-plane feature field by simulating the camera imaging process. To do this, we construct a 2D feature map with 3D geometry by sampling from the tri-plane feature field using the coordinates of points where the line of sight intersects with the scene. The aggregated multi-view geometric features are subsequently fed into the decoder for depth estimation. Extensive experiments on KITTI and NYUv2 datasets show that TSF-Depth achieves state-of-the-art performance. We also validate the generalization capability of our model on Make3D and ScanNet datasets.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向遮挡与弱纹理的单目深度，非双目双摄。

### 2. 核心内容
针对单目深度估计在反射、阴影遮挡和低纹理区域容易产生不连续或不完整深度图的问题，论文提出基于三维场景场表示的自监督框架，以更强的三维表征替代仅依赖前视二维特征的做法。该框架通过建模场景的三维结构来缓解复杂物理因素造成的深度歧义。实验表明该表示能提升复杂真实场景下的深度鲁棒性。其价值在于为遮挡和弱纹理深度估计提供可迁移思路，但设定仍是单目而非双摄小基线双目。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2025-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=gINO3tfVEP](https://openreview.net/forum?id=gINO3tfVEP)
