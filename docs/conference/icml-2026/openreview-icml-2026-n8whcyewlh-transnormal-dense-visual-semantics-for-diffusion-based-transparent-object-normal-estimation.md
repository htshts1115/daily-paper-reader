---
title: "TransNormal: Dense Visual Semantics for Diffusion-based Transparent Object Normal Estimation"
title_zh: TransNormal：面向扩散式透明物体法向估计的稠密视觉语义
authors: "Mingwei Li, Hehe Fan, Yi Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/0d414dd6ea2283be6ccf3f82c792849b6e633acf.pdf"
tags: ["query:mono-depth"]
score: 6.0
evidence: 面向透明物体的扩散先验单目法向估计
tldr: 针对透明物体单目法向估计受折射反射影响、传统深度与法向传感器易失效的问题，提出TransNormal框架，将预训练扩散先验适配为单步法向回归，并通过交叉注意力引入DINOv3稠密视觉语义以弥补透明表面纹理缺失。方法还结合多任务学习目标与小波正则化。实验表明该方法能更稳定地恢复透明物体几何，有助于实验室自动化与具身智能部署。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 透明物体的折射反射使传统深度与法向传感器易失效，单目法向估计困难。
method: 提出TransNormal，将扩散先验适配为单步法向回归，并用交叉注意力引入DINOv3稠密语义。
result: 结合多任务目标与小波正则，更稳定地恢复透明物体几何。
conclusion: 有助于实验室自动化与具身智能在透明场景中的部署。
---

## Abstract
Monocular normal estimation for transparent objects is critical for laboratory automation, yet it remains challenging due to complex light refraction and reflection. These optical properties often lead to catastrophic failures in conventional depth and normal sensors, hindering the deployment of embodied AI in scientific environments. We propose **TransNormal**, a novel framework that adapts pre-trained diffusion priors for single-step normal regression. To handle the lack of texture in transparent surfaces, TransNormal integrates dense visual semantics from DINOv3 via a cross-attention mechanism, providing strong geometric cues. Furthermore, we employ a multi-task learning objective and wavelet-based regularization to ensure the preservation of fine-grained structural details. To support this task, we introduce **TransNormal-Synthetic**, a physics-based dataset with high-fidelity normal maps for transparent labware. Extensive experiments demonstrate that TransNormal significantly outperforms state-of-the-art methods: on the ClearGrasp benchmark, it reduces mean error by 25.5\% and improves the best prior $11.25^\circ$ accuracy by 24.7\%; on ClearPose, it achieves a 17.7\% reduction in mean error. Code and dataset are publicly available at https://github.com/longxiang-ai/TransNormal.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向透明物体的扩散先验单目法向估计。

### 2. 核心内容
针对透明物体单目法向估计受折射反射影响、传统深度与法向传感器易失效的问题，提出TransNormal框架，将预训练扩散先验适配为单步法向回归，并通过交叉注意力引入DINOv3稠密视觉语义以弥补透明表面纹理缺失。方法还结合多任务学习目标与小波正则化。实验表明该方法能更稳定地恢复透明物体几何，有助于实验室自动化与具身智能部署。

### 3. 对应检索需求
monocular depth estimation for thin structures transparent objects and handheld objects。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=N8WHcyewlH](https://openreview.net/forum?id=N8WHcyewlH)
