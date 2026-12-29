---
title: "$R^3$: 3D Reconstruction via Relative Regression"
title_zh: R^3：基于相对回归的三维重建
authors: "Congrong Xu, Huachen Gao, Xingyu Chen, Yuliang Xiu, Jun Gao, Anpei Chen"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=FThHVwc2w4"
tags: ["query:mono-depth"]
score: 4.0
evidence: 用于前馈三维重建的相对回归与深度位姿估计
tldr: 针对前馈几何基础模型依赖全局坐标系、难以处理长序列和流式三维重建的问题，R^3 提出相对回归框架。该方法用轻量 MLP 预测带置信度的相对约束，并在训练损失加权和推理位姿聚合中统一使用这些置信度。该设计支持全上下文离线重建与流式重建，缓解了时间原点固定和位移无界增长带来的瓶颈，为可扩展三维几何感知提供了新思路。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有前馈几何基础模型受全局坐标系假设限制，长序列和流式重建时位移会无界增长。
method: 提出相对回归框架，用轻量 MLP 预测置信度加权的相对约束，并统一用于训练损失和位姿聚合。
result: 支持全上下文离线重建与流式重建，缓解固定时间原点和位移增长问题。
conclusion: 为长上下文三维重建提供了不依赖全局坐标系的相对回归方案。
---

## Abstract
Recent feed-forward geometry foundation models have demonstrated impressive generalization by recovering depth and poses in a single forward pass. However, these models are typically constrained by a global coordinate frame assumption. This dependency becomes a significant bottleneck for long-context and streaming reconstruction, as it forces the network to maintain an arbitrary temporal origin and handle translation magnitudes that grow unbounded over time. Our solution, which we call $R^3$, employs relative regression. We employ a lightweight MLP to predict confidence-weighted relative constraints. These confidences serve as a unified anchor: weighting losses during training and guiding pose aggregation during inference. $R^3$ supports both full-context offline reconstruction and causal, bounded-memory streaming. Our evaluation in both offline and streaming settings validates the effectiveness of our relative mechanism.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
用于前馈三维重建的相对回归与深度位姿估计。

### 2. 核心内容
针对前馈几何基础模型依赖全局坐标系、难以处理长序列和流式三维重建的问题，R^3 提出相对回归框架。该方法用轻量 MLP 预测带置信度的相对约束，并在训练损失加权和推理位姿聚合中统一使用这些置信度。该设计支持全上下文离线重建与流式重建，缓解了时间原点固定和位移无界增长带来的瓶颈，为可扩展三维几何感知提供了新思路。

### 3. 对应检索需求
relative depth prediction。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=FThHVwc2w4](https://openreview.net/forum?id=FThHVwc2w4)
