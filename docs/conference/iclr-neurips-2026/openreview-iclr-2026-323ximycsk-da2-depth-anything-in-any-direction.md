---
title: "DA$^{2}$: Depth Anything in Any Direction"
title_zh: DA2：任意方向上的 Depth Anything
authors: "Haodong Li, Wangguandong Zheng, Jing He, Yuhao LIU, Xin Lin, Xin Yang, Ying-Cong Chen, Chunchao Guo"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=323ximYcsk"
tags: ["query:mono-depth"]
score: 9.0
evidence: 面向全景深度的 Depth Anything 扩展，强调零样本泛化
tldr: 全景深度估计因全景数据稀缺而常受限于域内设置，球面畸变又使许多方法依赖透视切分，导致零样本泛化与效率不足。本文提出 DA2，即任意方向上的 Depth Anything，构建端到端全景深度估计器，直接处理全视场全景输入并避免低效的透视分割。该模型兼顾准确性、零样本泛化能力和推理效率，为稀缺全景数据条件下的深度估计提供了统一方案。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 全景数据稀缺使现有全景深度方法多局限于域内场景，同时球面畸变和透视切分降低了零样本泛化与效率。
method: 提出端到端全景深度估计器 DA2，基于 Depth Anything 思路直接处理全视场全景输入，避免透视切分。
result: 该方法在保持准确性的同时提升零样本泛化能力，并实现更高效的全景深度估计。
conclusion: DA2 为稀缺全景数据下的准确、可泛化且高效深度估计提供了统一框架。
---

## Abstract
Panorama has a full FoV (360$^\circ\times$180$^\circ$), offering a more complete visual description than perspective images.
Thanks to this characteristic, panoramic depth estimation is gaining increasing traction in 3D vision.
However, due to the scarcity of panoramic data, previous methods are often restricted to in-domain settings, leading to poor zero-shot generalization.
Furthermore, due to the spherical distortions inherent in panoramas, many approaches rely on perspective splitting (\textit{e.g.}, cubemaps),
which leads to suboptimal efficiency.
To address these challenges, we propose $\textbf{DA}$$^{\textbf{2}}$: $\textbf{D}$epth $\textbf{A}$nything in $\textbf{A}$ny $\textbf{D}$irection, an accurate, zero-shot generalizable, and fully end-to-end panoramic depth estimator.
Specifically, for scaling up panoramic data, we introduce a data curation engine for generating high-quality panoramic depth data from perspective, and create $\sim$543K panoramic RGB-depth pairs, bringing the total to $\sim$607K.
To further mitigate the spherical distortions, we present SphereViT, which explicitly leverages spherical coordinates to enforce the spherical geometric consistency in panoramic image features, yielding improved performance.
A comprehensive benchmark on multiple datasets clearly demonstrates DA$^{2}$'s SoTA performance, with an average 38\% improvement on AbsRel over the strongest zero-shot baseline.
Surprisingly, DA$^{2}$ even outperforms prior in-domain methods, highlighting its superior zero-shot generalization.
Moreover, as an end-to-end solution, DA$^{2}$ exhibits much higher efficiency over fusion-based approaches.
Both the code and the curated panoramic data have be released.
Project page: https://depth-any-in-any-dir.github.io/.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向全景深度的 Depth Anything 扩展，强调零样本泛化。

### 2. 核心内容
全景深度估计因全景数据稀缺而常受限于域内设置，球面畸变又使许多方法依赖透视切分，导致零样本泛化与效率不足。本文提出 DA2，即任意方向上的 Depth Anything，构建端到端全景深度估计器，直接处理全视场全景输入并避免低效的透视分割。该模型兼顾准确性、零样本泛化能力和推理效率，为稀缺全景数据条件下的深度估计提供了统一方案。

### 3. 对应检索需求
zero-shot depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=323ximYcsk](https://openreview.net/forum?id=323ximYcsk)
