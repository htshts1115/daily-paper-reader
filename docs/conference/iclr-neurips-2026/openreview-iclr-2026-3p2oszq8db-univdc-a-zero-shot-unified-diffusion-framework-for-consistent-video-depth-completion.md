---
title: "UniVDC: A Zero-Shot Unified Diffusion Framework for Consistent Video Depth Completion"
title_zh: UniVDC：面向一致视频深度补全的零样本统一扩散框架
authors: "Yupei Zeng, Haining Guan, Yuhang Dong, Chao.Lu, wanghuanran, Guanzhong Tian"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=3P2oSzQ8Db"
tags: ["query:mono-depth"]
score: 7.0
evidence: 利用相对深度先验进行零样本时空扩散视频深度补全
tldr: 动态视频深度补全需要在稀疏噪声测量、结构空洞和运动漂移下保持度量一致性与时间稳定性，但单帧方法缺少时间校正，现有视频方法又未充分利用稀疏几何。本文提出 UniVDC，首个统一的零样本时空扩散框架，融合来自深度估计器的细粒度相对深度、结构边缘等多源先验。该方法面向长程视频深度补全，旨在减轻尺度漂移和闪烁问题。其贡献在于将零样本扩散与多源几何语义先验结合，提升动态视频深度补全的稳定性。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 动态视频深度补全在稀疏噪声测量和结构空洞下难以兼顾度量一致性与时间稳定性，单帧方法缺少时间校正。
method: 提出 UniVDC，以零样本时空扩散框架融合稀疏几何、细粒度相对深度及结构边缘等多源先验进行长程视频深度补全。
result: 该框架利用多源几何语义先验减少尺度漂移和闪烁，实现更一致的视频深度补全。
conclusion: UniVDC 为零样本动态视频深度补全提供了统一扩散方案，并强化了相对深度先验的利用。
---

## Abstract
Recovering metrically consistent and temporally stable depth from dynamic videos remains challenging, particularly when sparse, noisy measurements coexist with structural voids, occlusion reveals, motion drift, and sensor dropouts. Under these conditions, single-frame methods lack temporal correction while existing video depth estimation approaches underutilize explicit sparse geometry, leading to scale drift and flicker. To address this, we introduce UniVDC, the first unified zero-shot spatiotemporal diffusion framework for long-range video depth completion. Our approach centers on multi-source geometric and semantic priors. We combine two geometric inputs: fine-grained relative depth with structural and edge cues from a depth estimator, and coarse metric depth obtained by inverse-distance–weighted interpolation of sparse measurements. Unlike methods that feed RGB frames directly, we extract global semantic features and inject them hierarchically into the diffusion network, yielding compact geometric inputs and scene context robust to frame-level appearance noise. A four-stage training protocol stabilizes prior fusion and calibrates the long-horizon scale. In inference, we introduce bidirectional overlapping sliding-window (BOSW) to reduce scale drift and boundary error accumulation over long sequences and alleviate occlusion in one-directional inference. Experiments show that UniVDC achieves state-of-the-art performance on multiple zero-shot video depth completion benchmarks in terms of completion accuracy, structural consistency, and temporal coherence.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用相对深度先验进行零样本时空扩散视频深度补全。

### 2. 核心内容
动态视频深度补全需要在稀疏噪声测量、结构空洞和运动漂移下保持度量一致性与时间稳定性，但单帧方法缺少时间校正，现有视频方法又未充分利用稀疏几何。本文提出 UniVDC，首个统一的零样本时空扩散框架，融合来自深度估计器的细粒度相对深度、结构边缘等多源先验。该方法面向长程视频深度补全，旨在减轻尺度漂移和闪烁问题。其贡献在于将零样本扩散与多源几何语义先验结合，提升动态视频深度补全的稳定性。

### 3. 对应检索需求
zero-shot depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=3P2oSzQ8Db](https://openreview.net/forum?id=3P2oSzQ8Db)
