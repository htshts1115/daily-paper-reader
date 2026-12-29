---
title: SHED Light on Segmentation for Monocular Depth Estimation
title_zh: SHED：以分割启发单目深度估计
authors: "Seung Hyun Lee, Sangwoo Mo, Stella X. Yu"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=AeIGeRFDAy"
tags: ["query:mono-depth"]
score: 9.0
evidence: 提出分割引导的编码器解码器用于单目深度估计
tldr: 现有单目深度估计基础模型虽依赖大规模预训练取得进展，却常将深度视为逐像素独立回归，导致物体形状模糊和结构不一致。本文提出SHED编码器解码器架构，将分割信息显式引入深度估计，从空间布局中施加几何先验。该设计试图让模型真正理解场景结构，并提升深度图中物体边界与几何一致性。该工作为单目深度估计提供了结构感知的新思路。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 现有深度基础模型逐像素回归，易忽略场景结构并产生物体形状模糊。
method: 提出SHED编码器解码器，将分割信息融入单目深度估计以显式引入空间布局几何先验。
result: 实验上旨在改善深度图结构一致性，使物体形状和几何边界更清晰可靠。
conclusion: 表明分割引导的结构先验有助于提升单目深度估计对场景布局的理解。
---

## Abstract
Monocular depth estimation is a dense prediction task that infers per-pixel depth from a single image, fundamental to 3D perception and robotics. There are extensively strong depth foundation models, supported by a backbone pre-trained with a massive scale of data. However, do these depth foundation models really understand the structure? Although real-world scenes exhibit strong structure, these methods treat it as an independent pixel-wise regression problem, often resulting in structural inconsistencies in depth maps, such as ambiguous object shapes. We propose SHED, a novel encoder-decoder architecture that enforces geometric prior explicitly from spatio-layout by incorporating segmentation into depth estimation. Inspired by the bidirectional hierarchical reasoning in human perception, SHED redesigns the vision transformer by replacing fixed patch tokens with segment tokens, which are hierarchically pooled in the encoder and unpooled in the decoder to reverse the hierarchy. The model is supervised only at the final output, and the intermediate segment hierarchy emerges naturally without explicit supervision. SHED offers three key advantages. First, it improves depth boundaries and segment coherence, and demonstrates robust cross-domain generalization. Second, it enables features and segments to better capture global scene layout. Third, it enhances 3D reconstruction and reveals part structures that conventional pixel-wise methods fail to capture.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
提出分割引导的编码器解码器用于单目深度估计。

### 2. 核心内容
现有单目深度估计基础模型虽依赖大规模预训练取得进展，却常将深度视为逐像素独立回归，导致物体形状模糊和结构不一致。本文提出SHED编码器解码器架构，将分割信息显式引入深度估计，从空间布局中施加几何先验。该设计试图让模型真正理解场景结构，并提升深度图中物体边界与几何一致性。该工作为单目深度估计提供了结构感知的新思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=AeIGeRFDAy](https://openreview.net/forum?id=AeIGeRFDAy)
