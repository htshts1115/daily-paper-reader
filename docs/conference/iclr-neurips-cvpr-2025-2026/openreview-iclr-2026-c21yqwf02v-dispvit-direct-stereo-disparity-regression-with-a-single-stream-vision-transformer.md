---
title: "DispViT: Direct Stereo Disparity Regression with a Single-Stream Vision Transformer"
title_zh: DispViT：基于单流视觉Transformer的直接立体视差回归
authors: "Tongfan Guan, Jiaxin Guo, Tianyu Huang, Jinhu Dong, Chen Wang, Yun-Hui Liu"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=c21yqwf02V"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 直接视差回归针对遮挡和非朗伯表面造成的匹配歧义
tldr: 针对基于代价体与迭代细化的立体匹配范式在遮挡和非朗伯表面等视觉歧义下易产生不可恢复误匹配的问题，本文提出DispViT，以单流视觉Transformer直接回归双目视差。方法将双目特征令牌化并在统一流中建模，结合概率化视差等轻量设计，避免显式匹配。该工作标志着从匹配中心向回归中心的范式转变，有助于提升歧义场景下的视差估计鲁棒性。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 传统立体匹配依赖代价体与迭代细化，遮挡和非朗伯表面造成的错误匹配难以恢复。
method: 提出单流视觉Transformer架构DispViT，将双目表征令牌化并直接回归视差，无需显式匹配。
result: 论文展示该回归范式可规避歧义导致的不可恢复匹配误差，并引入概率化视差等关键设计。
conclusion: DispViT推动立体视差估计由匹配中心转向回归中心，为遮挡等歧义场景提供新思路。
---

## Abstract
Deep stereo disparity estimation has long been dominated by a \textbf{matching-centric paradigm}, built on constructing cost volumes and iteratively refining local correspondences.
Despite its success, this paradigm exhibits an intrinsic vulnerability: visual ambiguities from occlusion or non-Lambertian surfaces invevitably induce errorneous matches that refinement cannot recover.
This paper introduces \textbf{DispViT}, a new architecture that establishes a \textbf{regression-centric paradigm}. 
Instead of explicit matching, DispViT directly regresses disparity from tokenized binocular representations using a single-stream Vision Transformer.
This is enabled by a set of lightweight yet critical designs, such as a probability-based disparity parameterization for stable training and an asymmetrically initialized stereo tokenizer for effective view distinction.
To better align the two views during stereo tokenization, we introduce a novel shift-embedding mechanism that encodes different disparity shifts into channel groups, preserving geometric cues even under large view displacements.
A lightweight refinement module then sharpens the regressed disparity map for fine-grained accuracy.
By prioritizing holistic regression over explicit matching, DispViT streamlines the stereo pipeline while improving robustness and efficiency.
Experiments on standard benchmarks show that our approach achieves state-of-the-art accuracy, with strong resilience to matching ambiguities and wide disparity ranges.
Code will be released.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
直接视差回归针对遮挡和非朗伯表面造成的匹配歧义。

### 2. 核心内容
针对基于代价体与迭代细化的立体匹配范式在遮挡和非朗伯表面等视觉歧义下易产生不可恢复误匹配的问题，本文提出DispViT，以单流视觉Transformer直接回归双目视差。方法将双目特征令牌化并在统一流中建模，结合概率化视差等轻量设计，避免显式匹配。该工作标志着从匹配中心向回归中心的范式转变，有助于提升歧义场景下的视差估计鲁棒性。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=c21yqwf02V](https://openreview.net/forum?id=c21yqwf02V)
