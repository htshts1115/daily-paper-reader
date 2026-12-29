---
title: "PVDepth: Panoramic Video Depth Estimation via Geometry-Aware Spatiotemporal Adaptation"
title_zh: PVDepth：基于几何感知时空自适应的全景视频深度估计
authors: "Chuanxin Song, Peixi Peng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/095fa6e7336ee8f522cf8b8da4e84d35179d279f.pdf"
tags: ["query:mono-depth"]
score: 6.0
evidence: 基于透视深度模型改造的全景视频深度估计
tldr: 全景视频深度估计受制于大规模训练数据稀缺，以及等距柱状投影带来的几何畸变与非线性时间动态，透视域深度模型难以直接迁移。为此作者构建了具有自然运动轨迹与无人机式漫游视角的大规模合成RGB-D全景视频数据集PanoCARLA，并提出端到端框架PVDepth，在透视视频深度模型基础上引入几何感知的时空自适应机制。实验表明该框架能有效缓解ERP畸变与时序不一致问题，提升全景深度估计质量，为VR与世界模型等应用提供了数据与模型基础。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 全景视频深度估计缺乏大规模训练数据，且等距柱状投影的几何畸变与时序动态使透视模型难以直接迁移。
method: 构建合成RGB-D全景视频数据集PanoCARLA，并提出PVDepth端到端框架，对透视视频深度模型进行几何感知的时空自适应改造。
result: 在PanoCARLA上训练后，PVDepth能更好地应对ERP畸变与非线性时间动态，取得更优的全景视频深度估计表现。
conclusion: 该工作同时贡献数据与模型，推动了全景视频深度估计及其在VR与世界模型中的应用。
---

## Abstract
Panoramic video depth estimation is pivotal for applications such as Virtual Reality and World Models. However, advancements in this field are impeded by two primary obstacles: the scarcity of large-scale training data and the unique spatiotemporal challenges of Equirectangular Projection (ERP), which hinder the direct transfer of perspective models.
In this paper, we first present **PanoCARLA**, a large-scale synthetic RGB-D panoramic video dataset, featuring natural motion trajectories and drone-like roaming perspectives. 
Building on this foundation, we propose **PVDepth**, an end-to-end framework adapted from perspective video depth models. 
To tackle ERP-specific geometric distortions and consequent non-linear temporal dynamics, we introduce two core mechanisms: (1) A *Progressive Sphere-aware Noise Initialization* strategy that anneals the noise distribution from planar to spherical, guiding the model to adapt to non-uniform information density; and (2) A *Cube-rectified Temporal Modeling* module that incorporates an auxiliary cubemap temporal branch to rectify non-linear temporal dynamics in the ERP domain.
Extensive experiments demonstrate that PVDepth achieves superior performance, generating geometrically accurate and temporally consistent depth sequences. Code and data will be released at https://github.com/ChuanxinSong/PVDepth.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于透视深度模型改造的全景视频深度估计。

### 2. 核心内容
全景视频深度估计受制于大规模训练数据稀缺，以及等距柱状投影带来的几何畸变与非线性时间动态，透视域深度模型难以直接迁移。为此作者构建了具有自然运动轨迹与无人机式漫游视角的大规模合成RGB-D全景视频数据集PanoCARLA，并提出端到端框架PVDepth，在透视视频深度模型基础上引入几何感知的时空自适应机制。实验表明该框架能有效缓解ERP畸变与时序不一致问题，提升全景深度估计质量，为VR与世界模型等应用提供了数据与模型基础。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=HwYgnZjxUB](https://openreview.net/forum?id=HwYgnZjxUB)
