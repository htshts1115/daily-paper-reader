---
title: "PatchRefiner V2: Fast and Lightweight Real-Domain High-Resolution Metric Depth Estimation"
title_zh: PatchRefiner V2：快速轻量的真实域高分辨率度量深度估计
authors: "Zhenyu Li, Wenqing Cui, Shariq Farooq Bhat, Peter Wonka"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=AAqeYdGdn2"
tags: ["query:mono-depth"]
score: 9.0
evidence: 快速轻量的高分辨率度量深度估计
tldr: 针对高分辨率深度估计依赖重型模型和多步推理、计算效率低的问题，PatchRefiner V2 提出快速轻量的度量深度估计框架。该方法用轻量编码器替代重型细化器，并引入由粗到细模块、引导去噪单元和噪声预训练策略来抑制轻量分支带来的噪声特征。该设计在降低模型规模和推理时间的同时保持高分辨率度量深度精度，为实时或资源受限场景的深度估计提供可行方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有高分辨率深度估计方法依赖重型模型和多步推理，计算效率低、推理时间长。
method: 用轻量编码器替代重型细化器，并提出由粗到细模块、引导去噪单元和噪声预训练策略。
result: 在降低模型规模和推理时间的同时，保持高分辨率度量深度估计性能。
conclusion: 为真实域高分辨率度量深度估计提供了快速轻量方案。
---

## Abstract
While current high-resolution depth estimation methods achieve strong results, they often suffer from computational inefficiencies due to reliance on heavyweight models and multiple inference steps, increasing inference time. To address this, we introduce PatchRefiner V2 (PRV2), which replaces heavy refiner models with lightweight encoders. This reduces model size and inference time but introduces noisy features. To overcome this, we propose a Coarse-to-Fine (C2F) module with a Guided Denoising Unit for refining and denoising the refiner features and a Noisy Pretraining strategy to pretrain the refiner branch to fully exploit the potential of the lightweight refiner branch. Additionally, we propose to adopt the Scale-and-Shift Invariant Gradient Matching (SSIGM) loss within local windows to enhance synthetic-to-real domain transfer. PRV2 outperforms state-of-the-art depth estimation methods on UnrealStereo4K in both accuracy and speed, using fewer parameters and faster inference. It also shows improved depth boundary delineation on real-world datasets like CityScapes, demonstrating its effectiveness.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
快速轻量的高分辨率度量深度估计。

### 2. 核心内容
针对高分辨率深度估计依赖重型模型和多步推理、计算效率低的问题，PatchRefiner V2 提出快速轻量的度量深度估计框架。该方法用轻量编码器替代重型细化器，并引入由粗到细模块、引导去噪单元和噪声预训练策略来抑制轻量分支带来的噪声特征。该设计在降低模型规模和推理时间的同时保持高分辨率度量深度精度，为实时或资源受限场景的深度估计提供可行方案。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=AAqeYdGdn2](https://openreview.net/forum?id=AAqeYdGdn2)
