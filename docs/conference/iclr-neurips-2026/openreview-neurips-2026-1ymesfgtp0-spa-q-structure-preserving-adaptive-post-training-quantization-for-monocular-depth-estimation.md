---
title: "SPA-Q: Structure-Preserving Adaptive Post-Training Quantization for Monocular Depth Estimation"
title_zh: SPA-Q：面向单目深度估计的结构保持自适应训练后量化
authors: "Jaemin Choi, Jincheol Yang, Nahyun Lim, Yun-Seong Jeong, Matti Zinke, Hyunwoo Yu, Suk-Ju Kang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=1YMesFGTP0"
tags: ["query:mono-depth"]
score: 8.0
evidence: 面向Depth Anything的高效部署提出结构保持的训练后量化
tldr: 针对Depth Anything等单目深度估计基础模型计算与内存开销大、难以高效部署的问题，本文提出SPA-Q结构保持自适应训练后量化方法。该方法针对查询与键投影独立量化破坏注意力结构、层间量化误差累积两个挑战，设计结构保持与自适应量化策略。摘要未给出具体数值结果，但目标是在低比特下保持深度估计精度并降低模型开销，为单目深度模型的移动端和实际部署提供压缩方案。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 单目深度估计基础模型如Depth Anything泛化强但计算与内存开销高，低比特训练后量化仍难以保持深度预测结构。
method: 提出SPA-Q，在训练后量化中保持查询-键交互形成的注意力结构，并自适应处理跨层累积的量化误差。
result: 摘要未报告具体数值，仅说明该方法面向Depth Anything的低比特量化，旨在兼顾压缩效率与深度估计精度。
conclusion: 为单目深度基础模型的低比特压缩和高效部署提供结构保持的量化思路。
---

## Abstract
Monocular depth estimation (MDE) has advanced rapidly with the emergence of foundation models such as Depth Anything.  Their transformer-based architectures provide strong generalization across diverse scenes and domains, but also incur high computational and memory cost, making efficient deployment challenging. Post-Training Quantization (PTQ) provides an efficient and practical solution for model compression, yet low-bit PTQ remains challenging for MDE models. When applying PTQ to Depth Anything, we identify two key challenges: (i) independently minimizing the quantization error of the query and key projections fails to preserve the attention maps induced by their interaction, and (ii) quantization errors accumulate across layers, resulting in intermediate feature distribution shifts. To address these issues, we propose SPA-Q, a Structure-Preserving Adaptive PTQ framework for MDE, consisting of two main components. First, Attention-Preserving Calibration (APC) determines query and key quantization parameters by matching the full-precision attention distribution. Second, Channel-Wise Distribution Alignment (CWDA) learns channel-wise affine transformations to mitigate quantization-induced distribution shifts, and the learned parameters are absorbed into the weights after training. Experimental results show that SPA-Q consistently outperforms existing PTQ methods under 4-bit quantization, achieving an average 25.9\% reduction in AbsRel and a 17.3\% improvement in $\delta_1$ across NYUv2 and KITTI datasets.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向Depth Anything的高效部署提出结构保持的训练后量化。

### 2. 核心内容
针对Depth Anything等单目深度估计基础模型计算与内存开销大、难以高效部署的问题，本文提出SPA-Q结构保持自适应训练后量化方法。该方法针对查询与键投影独立量化破坏注意力结构、层间量化误差累积两个挑战，设计结构保持与自适应量化策略。摘要未给出具体数值结果，但目标是在低比特下保持深度估计精度并降低模型开销，为单目深度模型的移动端和实际部署提供压缩方案。

### 3. 对应检索需求
lightweight depth model for mobile devices。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=1YMesFGTP0](https://openreview.net/forum?id=1YMesFGTP0)
