---
title: Recursive Autoregressive Depth Estimation with Continuous Token Modeling
title_zh: 基于连续标记建模的递归自回归深度估计
authors: "Jinchang Zhang, xinrou Kang, Guoyu Lu"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Y1Mo2RLon8"
tags: ["query:mono-depth"]
score: 9.0
evidence: 结合由粗到细自回归扩散的高效单目深度估计
tldr: 从单张RGB图像重建三维结构存在严重几何歧义与不确定性，且传统逐像素自回归生成速度过慢。论文提出分形视觉自回归加扩散框架用于单目深度估计，采用由粗到细的多尺度流程先预测低分辨率全局深度图再逐步细化到全像素精度。该方法旨在兼顾预测准确性与推理效率并缓解RGB到深度的模态差异。其贡献是为机器人等实时场景提供更高效的单目稠密深度融合方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 从单张RGB图像重建三维结构存在严重几何歧义和不确定性，而传统逐像素自回归生成对机器人应用过慢。
method: 提出分形视觉自回归加扩散框架，采用由粗到细的多尺度流程先预测低分辨率全局图再逐步细化至全像素精度。
result: 该方法旨在同时提升单目稠密深度融合的预测准确性与推理效率并缓解RGB到深度的模态差异。
conclusion: 为机器人感知等实时应用提供更高效的单目稠密深度融合思路并推动自回归生成在三维重建中的应用。
---

## Abstract
Monocular depth estimation is a cornerstone of robotic perception and computer vision, yet reconstructing 3-D structure from a single RGB image suffers from severe geometric ambiguity and uncertainty. Motivated by the recent success of autoregressive (AR) models in image generation, we introduce a Fractal Visual AR + Diffusion framework that predicts depth both accurately and efficiently. Conventional pixel-wise AR generation is too slow for robotic applications, so we design a coarse-to-fine, multi-scale autoregressive pipeline: the model first sketches a global depth map at low resolution and then refines it progressively to full pixel fidelity, greatly accelerating inference.
To bridge the RGB–Depth modality gap, each scale incorporates a Visual-Conditioned Feature Refinement (VCFR) module that fuses multi-scale image features with the current depth prediction, explicitly injecting geometric and textural cues. Because discretising continuous depth values can cause information loss and unstable training, we adopt a conditional denoising diffusion loss that models depth distributions directly in continuous latent space, fundamentally avoiding quantisation errors. Although the visual AR–diffusion paradigm boosts accuracy, its layer-by-layer generation still introduces latency. To reclaim speed, we abstract the Visual AR unit into a reusable base generator and invoke it recursively, forming a self-similar fractal architecture that preserves modelling power while cutting the inference path.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
结合由粗到细自回归扩散的高效单目深度估计。

### 2. 核心内容
从单张RGB图像重建三维结构存在严重几何歧义与不确定性，且传统逐像素自回归生成速度过慢。论文提出分形视觉自回归加扩散框架用于单目深度估计，采用由粗到细的多尺度流程先预测低分辨率全局深度图再逐步细化到全像素精度。该方法旨在兼顾预测准确性与推理效率并缓解RGB到深度的模态差异。其贡献是为机器人等实时场景提供更高效的单目稠密深度融合方案。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=Y1Mo2RLon8](https://openreview.net/forum?id=Y1Mo2RLon8)
