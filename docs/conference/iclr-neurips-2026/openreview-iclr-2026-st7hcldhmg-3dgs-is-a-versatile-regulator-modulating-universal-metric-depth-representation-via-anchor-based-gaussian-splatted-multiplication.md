---
title: "3DGS IS A VERSATILE REGULATOR: MODULATING UNIVERSAL METRIC-DEPTH REPRESENTATION VIA ANCHOR-BASED GAUSSIAN-SPLATTED MULTIPLICATION"
title_zh: 3DGS 作为通用调节器：通过基于锚点的高斯泼溅乘法调节通用度量深度表示
authors: "Ruikai Xu, Zhiwei Zhang, Weijian Zhang, Tianyu Jin, Qizhao, Zhizhong Zhang, Jingyu Gong, Yuan Xie, Lizhuang Ma"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=ST7hcldhmG"
tags: ["query:mono-depth"]
score: 9.0
evidence: 通过锚点乘子分解将零样本相对深度扩展到度量深度
tldr: 针对零样本仿射不变深度估计难以扩展到度量深度、现有深度基础模型缺少可靠尺度引导的问题，本文提出锚点-乘子分解范式。该方法利用稀疏点锚点提供度量尺度线索，并通过基于图像语义的高斯泼溅乘法稳定调节相对尺度几何结构。该框架区别于直接回归、深度补全和特征融合，为从相对深度恢复度量深度提供了新路径，有望提升深度基础模型的尺度泛化能力。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 零样本仿射不变深度估计进展显著，但现有深度基础模型缺少可靠度量尺度引导，难以扩展到度量深度。
method: 提出锚点-乘子分解范式，用稀疏点锚点提供尺度线索，并以语义条件的高斯泼溅乘法调节相对几何。
result: 为相对深度到度量深度的转换提供替代直接回归、补全和特征融合的新方案。
conclusion: 表明 3DGS 可作为通用调节器增强深度基础模型的度量尺度表示。
---

## Abstract
Recent advances in zero-shot affine-invariant depth estimation have achieved remarkable progress. However, extending relative depth to metric depth remains challenging due to the absence of reliable metric-scale guidance within existing depth foundation models. Building on this, we introduce a novel depth estimation paradigm—anchor–multiplier factorization—as an alternative to conventional approaches such as direct depth regression, depth completion, or feature-fusion methods. Our key insight is that sparse point anchors supply indispensable metric-scale cues, while relative-scale geometric structure can be stably regulated via Gaussian-splatted multiplication conditioned on image semantics. Accordingly, we implement GSD---an anchor-based Gaussian Splatting Depth Regulator for universal metric-depth restoration. We also propose the first theoretical analysis showing how anchor–multiplier factorization mitigates training divergence, and thereby improves metric restoration accuracy. Extensive experiments across diverse datasets demonstrate substantial accuracy gains over state-of-the-art baselines, highlighting the benefits of treating 3DGS not merely as a renderer, but as a versatile regulator for visual representation learning.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过锚点乘子分解将零样本相对深度扩展到度量深度。

### 2. 核心内容
针对零样本仿射不变深度估计难以扩展到度量深度、现有深度基础模型缺少可靠尺度引导的问题，本文提出锚点-乘子分解范式。该方法利用稀疏点锚点提供度量尺度线索，并通过基于图像语义的高斯泼溅乘法稳定调节相对尺度几何结构。该框架区别于直接回归、深度补全和特征融合，为从相对深度恢复度量深度提供了新路径，有望提升深度基础模型的尺度泛化能力。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=ST7hcldhmG](https://openreview.net/forum?id=ST7hcldhmG)
