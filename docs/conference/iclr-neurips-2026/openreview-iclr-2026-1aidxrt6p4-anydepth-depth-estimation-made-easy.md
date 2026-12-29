---
title: "AnyDepth: Depth Estimation Made Easy"
title_zh: AnyDepth：让深度估计变得简单
authors: "Zeyu Ren, Zeyu Zhang, Wukai Li, Hao Tang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=1aIDxrT6P4"
tags: ["query:mono-depth"]
score: 9.0
evidence: 轻量级零样本单目深度估计框架
tldr: 针对现有单目深度估计模型依赖传统编码器、复杂解码器和大规模训练集，导致效率与泛化受限的问题，AnyDepth 提出轻量高效的训练框架。该方法首次将 DINOv3 用于零样本单目深度估计，设计轻量解码器 SDT 降低参数量与计算开销，并基于数据特征提出样本过滤策略。实验表明该框架在保持精度的同时提升效率与泛化能力，为轻量深度模型部署提供新思路。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 现有单目深度估计模型依赖复杂编码解码器和大规模训练集，效率与泛化受限。
method: 提出轻量训练框架，首次将 DINOv3 用于零样本深度估计，并设计 SDT 解码器与样本过滤策略。
result: 在保持精度的同时降低参数量和计算成本，并提升零样本泛化表现。
conclusion: 为高效、可泛化的单目深度估计提供了轻量化训练方案。
---

## Abstract
Recent monocular depth estimation models have achieved impressive performance. However, they typically rely on traditional encoders, complex decoders, and large training sets, which collectively limit their efficiency and generalization. In this work, we pursue a complementary approach: building a lightweight and efficient training framework without sacrificing accuracy. First, we apply DINOv3 to zero-shot monocular depth estimation for the first time. Secondly, we design a lightweight decoder SDT to reduce the number of parameters and computational cost while maintaining performance. Third, inspired by data-centric learning, we first analyze the characteristics that a high-quality sample should possess and then propose a filtering strategy based on these characteristics to filter out low-quality samples, thereby reducing dataset size while improving model training quality. Experiments on multiple benchmarks demonstrate that, despite using fewer parameters and data, our method achieves comparable or even higher accuracy than similar methods at larger scale. Our work emphasizes the integration of visual backbone performance, decoder efficiency, and data quality to explore more efficient and simple zero-shot monocular depth estimation pipelines.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
轻量级零样本单目深度估计框架。

### 2. 核心内容
针对现有单目深度估计模型依赖传统编码器、复杂解码器和大规模训练集，导致效率与泛化受限的问题，AnyDepth 提出轻量高效的训练框架。该方法首次将 DINOv3 用于零样本单目深度估计，设计轻量解码器 SDT 降低参数量与计算开销，并基于数据特征提出样本过滤策略。实验表明该框架在保持精度的同时提升效率与泛化能力，为轻量深度模型部署提供新思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=1aIDxrT6P4](https://openreview.net/forum?id=1aIDxrT6P4)
