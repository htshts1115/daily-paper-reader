---
title: Depth Anything with Any Prior
title_zh: 带有任意先验的 Depth Anything
authors: "Zehan Wang, Siyu Chen, Lihe Yang, Jialei Wang, Ziang Zhang, Hengshuang Zhao, Zhou Zhao"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=IROtFft9Q4"
tags: ["query:mono-depth"]
score: 10.0
evidence: 融合度量深度先验与相对深度结构，生成稠密度量深度图
tldr: 针对深度测量先验稀疏且不完整、而相对深度预测完整但缺少度量尺度的问题，本文提出 Prior Depth Anything 框架。该方法通过由粗到细的流程，结合像素级度量对齐、距离感知加权与条件化单目深度模型，逐步融合两类互补深度源并抑制先验噪声。实验表明其能够生成准确、稠密且细节丰富的度量深度图，并提升跨场景泛化能力，为任意场景的度量深度估计提供了通用方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有深度测量先验往往稀疏且不完整，而相对深度预测缺少度量尺度，难以直接得到稠密准确的度量深度图。
method: 提出由粗到细融合框架，结合像素级度量对齐、距离感知加权和条件化单目深度估计模型，逐步整合互补深度源。
result: 该方法可生成准确、稠密且细节丰富的度量深度图，并有效缩小不同先验模式间的域差距。
conclusion: 表明融合度量先验与相对几何结构能够提升任意场景度量深度估计的泛化性与实用性。
---

## Abstract
This work presents Prior Depth Anything, a framework that combines incomplete but precise metric information in depth measurement with relative but complete geometric structures in depth prediction, generating accurate, dense, and detailed metric depth maps for any scene. To this end, we design a coarse-to-fine pipeline to progressively integrate the two complementary depth sources. First, we introduce pixel-level metric alignment and distance-aware weighting to pre-fill diverse metric priors by explicitly using depth prediction. It effectively narrows the domain gap between prior patterns, enhancing generalization across varying scenarios. Second, we develop a conditioned monocular depth estimation (MDE) model to refine the inherent noise of depth priors. By conditioning on the normalized pre-filled prior and prediction, the model further implicitly merges the two complementary depth sources. Our model showcases impressive zero-shot generalization across depth completion, super-resolution, and inpainting over 7 real-world datasets, matching or even surpassing previous task-specific methods. More importantly, it performs well on challenging, unseen mixed priors and enables test-time improvements by switching prediction models, providing a flexible accuracy-efficiency trade-off while evolving with advancements in MDE models.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
融合度量深度先验与相对深度结构，生成稠密度量深度图。

### 2. 核心内容
针对深度测量先验稀疏且不完整、而相对深度预测完整但缺少度量尺度的问题，本文提出 Prior Depth Anything 框架。该方法通过由粗到细的流程，结合像素级度量对齐、距离感知加权与条件化单目深度模型，逐步融合两类互补深度源并抑制先验噪声。实验表明其能够生成准确、稠密且细节丰富的度量深度图，并提升跨场景泛化能力，为任意场景的度量深度估计提供了通用方案。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=IROtFft9Q4](https://openreview.net/forum?id=IROtFft9Q4)
