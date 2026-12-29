---
title: "GHOST: Geometry-Guided Hallucination of Opaque Surface Textures"
title_zh: GHOST：几何引导的不透明表面纹理幻觉
authors: "Langxu Zhao, Zuan Gu, Tianhan Gao"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/3d7c80135ccc843de6a39c3dfceed7940fd49b14.pdf"
tags: ["query:mono-depth"]
score: 6.0
evidence: 预处理透明区域以改善深度估计几何质量
tldr: 透明物体违背朗伯假设，导致深度估计与三维重建出现严重几何退化。本文提出几何引导的预处理框架GHOST，利用TransDINO与TransDecomp分离透明掩码与物理属性，再由DAF-Net恢复表面法线先验，并由GeoSemTransNet合成纹理丰富的类不透明表示。该流程无需重新训练下游模型即可接入现有深度估计与重建管线，为透明区域几何感知提供了可复用的前端方案。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 透明物体违背朗伯假设，造成深度估计与三维重建中严重的几何退化，制约下游任务表现。
method: GHOST用视觉基础模型分离透明掩码与物理属性，恢复表面法线先验，再合成纹理丰富的类不透明区域表示。
result: 该框架可将透明区域转为结构一致的类不透明纹理，无需重训练下游模型即可改善深度与几何质量。
conclusion: 提供了一种可插拔的透明物体几何预处理方案，缓解透明区域深度退化问题。
---

## Abstract
Transparent objects pose a fundamental challenge for depth estimation and 3D reconstruction due to their violation of Lambertian assumptions, leading to severe geometry degradation in downstream tasks. To address this, we propose a novel geometry-guided preprocessing framework GHOST that leverages visual foundation models to transform transparent regions into opaque, structurally consistent representations without requiring downstream model retraining. Specifically, our pipeline utilizes (1) TransDINO and (2) TransDecomp to disentangle masks and transparency physical properties, while (3) DAF-Net recovers surface normal priors to encode geometric curvature. Subsequently, (4) GeoSemTransNet integrates these multi-modal cues to synthesize a texture-rich opaque RGB image that preserves the transparent object's 3D structure. Extensive experiments demonstrate that our method significantly enhances the accuracy of state-of-the-art depth estimation and reconstruction models on transparent objects by restoring essential photometric cues.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
预处理透明区域以改善深度估计几何质量。

### 2. 核心内容
透明物体违背朗伯假设，导致深度估计与三维重建出现严重几何退化。本文提出几何引导的预处理框架GHOST，利用TransDINO与TransDecomp分离透明掩码与物理属性，再由DAF-Net恢复表面法线先验，并由GeoSemTransNet合成纹理丰富的类不透明表示。该流程无需重新训练下游模型即可接入现有深度估计与重建管线，为透明区域几何感知提供了可复用的前端方案。

### 3. 对应检索需求
monocular depth estimation for thin structures transparent objects and handheld objects。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=E90S2T7S5T](https://openreview.net/forum?id=E90S2T7S5T)
