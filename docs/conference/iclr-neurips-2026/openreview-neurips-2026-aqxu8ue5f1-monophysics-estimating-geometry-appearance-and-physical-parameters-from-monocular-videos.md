---
title: "MonoPhysics: Estimating Geometry, Appearance, and Physical Parameters from Monocular Videos"
title_zh: MonoPhysics：从单目视频估计几何、外观与物理参数
authors: "Daniel Rho, Jun M Choi, Matthew Thornton, Biswadip Dey, Roni Sengupta"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=aqxU8UE5f1"
tags: ["query:mono-depth"]
score: 4.0
evidence: 单目逆物理估计形貌与物理参数并处理尺度歧义
tldr: 多视角逆物理方法依赖跨视角几何约束来消除尺度歧义，而单目视频缺少此类约束，易出现尺度不确定、几何失真和外观与物理仿真耦合薄弱的问题。本文提出MonoPhysics框架，将可微物质点法仿真与三维高斯泼溅结合，并通过全局尺度对齐、物理感知几何细化等视觉-物理桥梁，从单视角视频联合估计形变物体的几何、外观与物理参数。该工作为单目条件下的逆物理重建提供了可行路径，但其目标偏向物理参数与形变仿真，与通用自然场景相对深度或度量深度预测仍有差异。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有多视角逆物理方法依靠跨视角约束求解尺度与三维结构，单目设置下这些约束缺失，导致严重尺度歧义和几何不准。
method: 提出MonoPhysics框架，结合可微物质点法仿真与三维高斯泼溅，并引入全局尺度对齐与物理感知几何细化等视觉-物理桥梁。
result: 方法在单目视频设置下联合优化形变物体的几何、外观与物理参数，缓解尺度歧义并提升外观优化与物理仿真的耦合。
conclusion: 该工作将逆物理估计推广到单目场景，为缺少多视角约束时的形变物体建模提供了新思路。
---

## Abstract
Existing inverse physics methods recover physical parameters from multi-view videos, where geometric constraints across views resolve scale and 3D structure. In monocular settings, however, such constraints are absent, leading to severe scale ambiguity, inaccurate geometry, and weak coupling between appearance optimization and physical simulation. We propose MonoPhysics, a framework for monocular inverse physics estimation of deformable objects using differentiable MPM simulation and 3D Gaussian Splatting, which jointly optimizes geometry, appearance, and physical parameters from a single camera view. We address these challenges through three visual-physical bridges: global scale alignment, physics-aware geometry refinement, and a differentiable position map, which together enable accurate optimization from image-space losses alone. We evaluate on Vid2Sim and our new dataset of elastic and plastic objects, showing that MonoPhysics outperforms existing baselines in monocular settings and achieves performance comparable to multi-view baselines using only a single camera.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
单目逆物理估计形貌与物理参数并处理尺度歧义。

### 2. 核心内容
多视角逆物理方法依赖跨视角几何约束来消除尺度歧义，而单目视频缺少此类约束，易出现尺度不确定、几何失真和外观与物理仿真耦合薄弱的问题。本文提出MonoPhysics框架，将可微物质点法仿真与三维高斯泼溅结合，并通过全局尺度对齐、物理感知几何细化等视觉-物理桥梁，从单视角视频联合估计形变物体的几何、外观与物理参数。该工作为单目条件下的逆物理重建提供了可行路径，但其目标偏向物理参数与形变仿真，与通用自然场景相对深度或度量深度预测仍有差异。

### 3. 对应检索需求
Papers central to 单目深度估计，用于人像虚化、主体背景层次、手持物和头戴物深度判断。, especially work that connects or combines: monocular depth estimation; relative depth prediction; metric depth estimation; zero-shot depth estimation; depth foundation model; Depth Anything model; monocular depth estimation for portrait bokeh and mobile photography; lightweight depth model for mobile devices; monocular depth estimation for thin structures transparent objects and handheld objects; depth foundation model for zero shot generalization in real world images.

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=aqxU8UE5f1](https://openreview.net/forum?id=aqxU8UE5f1)
