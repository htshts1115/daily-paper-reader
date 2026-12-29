---
title: "Click3R: Interactive Stereo 3D Reconstruction with Sparse Correspondence Clicks"
title_zh: Click3R：基于稀疏对应点击的交互式立体三维重建
authors: "Hao Gu, Jin Yao, Zezhou Cheng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=tr4R2c2FLR"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 利用稀疏点击交互式纠正弱纹理和大视角歧义下的立体重建
tldr: 针对前馈立体三维重建模型输出不可修正、失败时缺乏纠正机制的问题，Click3R利用用户提供的少量跨视角对应点击注入几何约束。该方法通过轻量级点对应适配器增强网络，在重复纹理、对称结构、大视角变化和弱纹理区域缓解歧义。实验表明交互式修正能改善挑战场景下的重建结果，为立体三维重建提供了可纠错的人机交互途径。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 前馈立体三维重建模型输出不可更改，在困难场景失败时无法纠正。
method: 通过轻量级点对应适配器将用户稀疏跨视角点击作为几何约束注入网络。
result: 在重复纹理、对称结构、大视角和弱纹理等场景中缓解歧义并改善重建。
conclusion: 为立体三维重建提供了一种可交互纠错的框架。
---

## Abstract
Despite impressive progress, existing feed-forward stereo 3D reconstruction models produce a single, irrevocable prediction. When these models fail, there is no mechanism to correct their mistakes. We introduce Click3R, a framework for interactive geometric correction of feed-forward models using sparse human correspondence clicks. Given an image pair and a small set of cross-view point correspondences provided by a user, Click3R injects geometric constraints into the 3D reconstruction networks through a lightweight point correspondence adapter, enabling the model to resolve ambiguities in challenging scenarios such as repetitive textures, symmetric structures, large viewpoint changes, or textureless regions. To evaluate interactive reconstruction, we curate a challenging benchmark specifically designed to expose failure modes of existing feed-forward stereo 3D reconstruction methods. Experiments show that Click3R dramatically reduces reconstruction error with as few as a single correspondence click, improving performance on both standard benchmarks and our curated dataset. Our results demonstrate that sparse human interaction provides an effective and practical mechanism for correcting geometric reconstruction errors.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用稀疏点击交互式纠正弱纹理和大视角歧义下的立体重建。

### 2. 核心内容
针对前馈立体三维重建模型输出不可修正、失败时缺乏纠正机制的问题，Click3R利用用户提供的少量跨视角对应点击注入几何约束。该方法通过轻量级点对应适配器增强网络，在重复纹理、对称结构、大视角变化和弱纹理区域缓解歧义。实验表明交互式修正能改善挑战场景下的重建结果，为立体三维重建提供了可纠错的人机交互途径。

### 3. 对应检索需求
unrectified stereo matching robust to calibration and rectification errors。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=tr4R2c2FLR](https://openreview.net/forum?id=tr4R2c2FLR)
