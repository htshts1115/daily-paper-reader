---
title: "WorldMirror: Universal 3D World Reconstruction with Any-Prior Prompting"
title_zh: WorldMirror：基于任意先验提示的通用三维世界重建
authors: "Yifan Liu, Zhiyuan Min, Zhenwei Wang, Junta Wu, Tengfei Wang, Yixuan Yuan, Yawei Luo, Chunchao Guo"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/d37648c3826e3031b270765b6a36790ab19140f8.pdf"
tags: ["query:mono-depth"]
score: 5.0
evidence: 统一前馈三维几何预测，可输出多视角深度图等多种三维表示
tldr: 针对现有三维几何预测方法受限于单一输入或特定任务的问题，本文提出WorldMirror统一前馈模型。该模型可灵活融合相机位姿、内参和深度图等几何先验，同时生成稠密点云、多视角深度图、相机参数、表面法线和三维高斯。实验表明先验注入对多项任务均有普遍增益，说明输入灵活性与多任务预测相互促进，为通用三维重建提供基础模型式方案。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 现有三维几何预测方法多受限于图像输入或单一任务，难以灵活融合多种几何先验。
method: 提出WorldMirror统一前馈模型，融合相机位姿、内参和深度先验并多任务输出三维表示。
result: 模型可同时生成点云、多视角深度、相机参数、法线和三维高斯，并在多项基准取得先进性能。
conclusion: 先验注入与多任务预测相互促进，为通用三维世界重建提供统一基础模型思路。
---

## Abstract
We present WorldMirror, a unified feed-forward model for comprehensive 3D geometric prediction tasks. 
Unlike existing methods constrained to image-only inputs or customized for a specific task, our framework flexibly integrates diverse geometric priors, including camera poses, intrinsics, and depth maps, while simultaneously generating multiple 3D representations: dense point clouds, multi-view depth maps, camera parameters, surface normals, and 3D Gaussians. Remarkably, prior injection yields universal gains across all tasks, suggesting that input flexibility and multi-task prediction are mutually reinforcing. WorldMirror achieves state-of-the-art performance across diverse benchmarks from camera, point map, depth, and surface normal estimation to novel view synthesis, while maintaining the efficiency of feed-forward inference. Code and model weights are publicly available at https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
统一前馈三维几何预测，可输出多视角深度图等多种三维表示。

### 2. 核心内容
针对现有三维几何预测方法受限于单一输入或特定任务的问题，本文提出WorldMirror统一前馈模型。该模型可灵活融合相机位姿、内参和深度图等几何先验，同时生成稠密点云、多视角深度图、相机参数、表面法线和三维高斯。实验表明先验注入对多项任务均有普遍增益，说明输入灵活性与多任务预测相互促进，为通用三维重建提供基础模型式方案。

### 3. 对应检索需求
depth foundation model。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=HFNJOpXHfm](https://openreview.net/forum?id=HFNJOpXHfm)
