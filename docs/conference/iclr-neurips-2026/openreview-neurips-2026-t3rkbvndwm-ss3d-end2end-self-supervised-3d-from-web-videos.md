---
title: "SS3D: End2End Self-Supervised 3D from Web Videos"
title_zh: SS3D：面向网络视频的端到端自监督三维估计
authors: "Marwane Hariat, Gianni Franchi, David Filliat, Antoine Manzanera"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=t3RKBvndwm"
tags: ["query:mono-depth"]
score: 7.0
evidence: 前馈单目视频三维估计器联合预测深度、自身运动和内参
tldr: 从无约束网络视频中学习单目三维估计面临多视角可观测性弱和语料异质性强的问题。本文提出 SS3D，一种基于运动恢复结构的网络规模自监督预训练流程，模型在单次前向中联合预测深度、自身运动和内参。为稳定训练，作者采用内参优先的两阶段策略、多视角信号代理筛选课程以及专家蒸馏。基于大规模网络视频预训练后，模型在跨域三维估计上表现出较强泛化能力。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 网络视频规模大但多视角可观测性弱且语料异质，限制了自监督单目三维估计的可扩展性。
method: 提出 SS3D，用运动恢复结构自监督预训练前馈模型，联合预测深度、自身运动和内参，并采用多视角筛选与专家蒸馏。
result: 在过滤后的网络视频上预训练后，模型作为统一三维估计器展现出较强的跨域泛化能力。
conclusion: 该工作说明网络规模自监督预训练可提升单目视频三维估计的统一性与泛化性。
---

## Abstract
We present SS3D, a web-scale SfM-based self-supervision pretraining pipeline for feed-forward 3D estimation from monocular video. Our model jointly predicts depth, ego-motion, and intrinsics in a single forward pass and is trained/evaluated as a coherent end-to-end 3D estimator. To stabilize joint learning, we use an intrinsics-first two-stage schedule and a unified single-checkpoint evaluation protocol. Scaling SfM self-supervision to unconstrained web video is challenging due to weak multi-view observability and strong corpus heterogeneity; we address these with a multi-view signal proxy (MVS) used for filtering and curriculum sampling, and with expert training distilled into a single student. Pretraining on YouTube-8M (~ 100M frames after filtering) yields strong cross-domain zero-shot transfer and improved fine-tuning performance over prior self-supervised baselines. We release the pretrained checkpoint and code.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
前馈单目视频三维估计器联合预测深度、自身运动和内参。

### 2. 核心内容
从无约束网络视频中学习单目三维估计面临多视角可观测性弱和语料异质性强的问题。本文提出 SS3D，一种基于运动恢复结构的网络规模自监督预训练流程，模型在单次前向中联合预测深度、自身运动和内参。为稳定训练，作者采用内参优先的两阶段策略、多视角信号代理筛选课程以及专家蒸馏。基于大规模网络视频预训练后，模型在跨域三维估计上表现出较强泛化能力。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=t3RKBvndwm](https://openreview.net/forum?id=t3RKBvndwm)
