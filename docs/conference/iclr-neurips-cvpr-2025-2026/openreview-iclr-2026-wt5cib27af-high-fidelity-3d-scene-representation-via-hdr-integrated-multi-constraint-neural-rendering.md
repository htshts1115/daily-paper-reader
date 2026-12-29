---
title: High-Fidelity 3D Scene Representation via HDR-Integrated Multi-Constraint Neural Rendering
title_zh: 基于HDR集成多约束神经渲染的高保真三维场景表示
authors: "Zhicheng Wang, Hao Tang, Gang Wei, Guanxun Zhao"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Wt5CiB27af"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 深度引导监督改善弱纹理与跨视角不一致
tldr: 现有神经渲染方法在复杂光照、弱纹理区域以及相机ISP管线导致的跨视角不一致下容易退化。本文提出统一场景表示框架，通过深度引导的虚拟视角生成与多视角一致性先验加密几何监督，并用双边滤波消除ISP增强残差。方法在弱纹理和噪声区域提升重建保真度，将相机内处理与辐射场优化解耦，为高质量三维场景表示提供了新的约束设计思路。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 神经渲染在复杂光照、弱纹理区域及相机ISP管线导致的跨视角不一致下性能明显退化。
method: 提出深度引导虚拟视角生成、双边滤波去除ISP残差以及语义引导延迟高斯场重建的统一框架。
result: 摘要未给出量化指标，但方法在弱纹理和噪声区域提升了重建保真度与视角一致性。
conclusion: 通过多约束与HDR集成将相机内处理与辐射场优化解耦，改善三维场景重建质量。
---

## Abstract
Recent advances in neural rendering have markedly improved 3D reconstruction and novel view synthesis, yet methods still degrade under complex illumination, weak or low‑texture regions, and cross‑view inconsistencies from camera ISP pipelines. We propose a unified scene representation framework that densifies geometric supervision via depth‑guided virtual view generation plus multi‑view consistency priors, improving fidelity in weak‑texture and noisy areas; enforces view‑independent radiance consistency through bilateral filtering that removes ISP enhancement residuals, decoupling in‑camera processing from radiance field optimization; and performs semantics‑guided deferred 3D Gaussian field reconstruction fusing pretrained high‑level semantic features with material parameters for challenging materials and lighting. It further models scene radiance explicitly with a learnable asymmetric tone‑mapping grid to more accurately infer pixel colors and maintain HDR detail, and employs a coarse‑to‑fine optimization schedule improving stability and convergence. Experiments across indoor and outdoor datasets show consistent quantitative and qualitative gains in reconstruction fidelity and novel view synthesis, with robustness under sparse inputs, weak textures, complex illumination, and HDR conditions, underscoring the benefits of integrating geometric, photometric, and semantic priors in real-world deployments.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
深度引导监督改善弱纹理与跨视角不一致。

### 2. 核心内容
现有神经渲染方法在复杂光照、弱纹理区域以及相机ISP管线导致的跨视角不一致下容易退化。本文提出统一场景表示框架，通过深度引导的虚拟视角生成与多视角一致性先验加密几何监督，并用双边滤波消除ISP增强残差。方法在弱纹理和噪声区域提升重建保真度，将相机内处理与辐射场优化解耦，为高质量三维场景表示提供了新的约束设计思路。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=Wt5CiB27af](https://openreview.net/forum?id=Wt5CiB27af)
