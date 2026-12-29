---
title: Boosting Monocular Metric Depth Estimation via Bokeh Rendering
title_zh: 通过散景渲染提升单目度量深度估计
authors: "Hangwei Zhang, Armando Fortes, Tianyi Wei, Xingang Pan"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/1f3b6489c9d5cb56535cae56abc6d1845969cfc7.pdf"
tags: ["query:mono-depth"]
score: 9.0
evidence: 利用合成散焦与散景渲染提升单目度量深度估计
tldr: 针对现有散景渲染依赖噪声深度图、而单目度量深度模型在无纹理或远距离区域易失效的问题，本文提出BokehDepth两阶段框架。方法将合成散焦视为无需监督的几何信号，先用物理生成模型从单张图像产生校准散景堆栈，再据此增强度量深度估计。该框架利用散景与深度的光学互惠关系，为单目度量深度估计和高质量散景渲染提供统一思路。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 散景渲染与深度估计存在光学互惠关系，但现有方法未能充分利用，且度量深度在弱纹理区域易失效。
method: 提出BokehDepth两阶段框架，将合成散焦作为无监督几何信号，用物理生成模型产生校准散景堆栈。
result: 该框架借助散焦线索增强单目度量深度估计，并改善散景渲染对噪声深度图的依赖。
conclusion: 工作揭示了散景与深度估计的互补性，为度量深度预测和高质量虚化提供新途径。
---

## Abstract
Bokeh rendering and depth estimation share a fundamental optical connection, yet existing methods fail to fully exploit this reciprocity. Conventional bokeh pipelines rely heavily on noisy depth maps that inevitably introduce visual artifacts. Conversely, existing monocular depth models typically follow two flawed paradigms. Generative diffusion-based frameworks often lack consistent metric scale. Meanwhile, feed-forward metric depth models frequently fail in textureless or distant regions where defocus blur can provide geometric information. We propose BokehDepth, a two-stage framework that treats synthetic defocus as a supervision-free geometric signal. In the first stage, a physically grounded generative model produces calibrated bokeh stacks from a single sharp input without requiring prior depth input. Subsequently, a lightweight defocus-aware aggregation module integrates these stacks into the encoder of a depth estimation framework. This mechanism allows the model to extract consistent geometric features from the defocus dimension while keeping the decoder architecture unchanged. Experiments demonstrate that BokehDepth achieves superior visual bokeh fidelity compared to depth-dependent rendering baselines and consistently enhances the metric accuracy of state-of-the-art monocular depth models.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用合成散焦与散景渲染提升单目度量深度估计。

### 2. 核心内容
针对现有散景渲染依赖噪声深度图、而单目度量深度模型在无纹理或远距离区域易失效的问题，本文提出BokehDepth两阶段框架。方法将合成散焦视为无需监督的几何信号，先用物理生成模型从单张图像产生校准散景堆栈，再据此增强度量深度估计。该框架利用散景与深度的光学互惠关系，为单目度量深度估计和高质量散景渲染提供统一思路。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=B3YoryA3VD](https://openreview.net/forum?id=B3YoryA3VD)
