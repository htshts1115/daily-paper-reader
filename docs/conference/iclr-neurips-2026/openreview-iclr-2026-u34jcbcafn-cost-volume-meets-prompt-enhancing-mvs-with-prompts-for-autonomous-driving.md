---
title: "Cost Volume Meets Prompt: Enhancing MVS with Prompts for Autonomous Driving"
title_zh: 代价体遇上提示：利用提示增强自动驾驶多视图立体
authors: "Qihao Sun, Jiarun Liu, Ziqian Ni, Jianyun Xu, Sheng Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=u34JCBCAfN"
tags: ["query:mono-depth"]
score: 4.0
evidence: 面向度量深度估计，结合零样本基础模型与MVS提示
tldr: 针对自动驾驶大范围与光照变化下零样本度量深度基础模型失真，以及多视图立体在弱视差和无纹理区域失效、稀疏LiDAR提示含噪声的问题，本文提出Prompt-MVS跨视图提示增强框架。该方法将LiDAR派生提示以可微方式注入代价体构建过程，把几何一致性与提示信息结合用于度量深度估计。摘要未报告具体定量结果，但该思路旨在提升复杂场景下的度量深度稳健性，为自动驾驶感知提供可迁移的跨视图增强方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 自动驾驶大范围与光照变化下，零样本度量深度基础模型仍存在失真，而MVS在弱视差区域失效且稀疏LiDAR提示含噪声。
method: 提出Prompt-MVS，将LiDAR派生提示以可微方式注入代价体构建，实现跨视图提示增强的度量深度估计。
result: 摘要未给出具体定量结果，仅说明该框架可结合MVS几何一致性与提示信息缓解上述失真和噪声。
conclusion: 为自动驾驶度量深度估计提供融合几何与提示的跨视图增强思路。
---

## Abstract
Metric depth is foundational for perception, prediction, and planning in autonomous driving.
Recent zero-shot metric depth foundation models still exhibit substantial distortions under large-scale ranges and diverse illumination.
While multi-view stereo (MVS) offers geometric consistency, it fails in regions with weak parallax or textureless areas. 
On the other hand, directly using sparse LiDAR points as per-view prompts introduces noise and gaps due to occlusion, sparsity, and projection misalignment.
To address these challenges, we introduce \textbf{Prompt-MVS}, a cross-view prompt-enhanced framework for metric depth estimation.
Our key insight is to inject LiDAR-derived prompts into the cost volume construction process through a differentiable, matching-aware fusion module, enabling the model to leverage accurate metric cues while preserving dense geometric consistency provided by the MVS process.
Furthermore, we propose depth-spatial alternating attention (DSAA), which combines spatial information with depth context, significantly improving multi-view geometric consistency.
Experiments on KITTI, DDAD, and NYUv2 demonstrate the effectiveness of Prompt-MVS, which outperforms state-of-the-art methods by up to 34.6\% in scale consistency.
Notably, our method remains effective even with missing or highly sparse prompts and produces stable metric depth under severe occlusion, weak texture, and long-range scenes, demonstrating strong robustness and generalization.
Our code will be publicly available.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向度量深度估计，结合零样本基础模型与MVS提示。

### 2. 核心内容
针对自动驾驶大范围与光照变化下零样本度量深度基础模型失真，以及多视图立体在弱视差和无纹理区域失效、稀疏LiDAR提示含噪声的问题，本文提出Prompt-MVS跨视图提示增强框架。该方法将LiDAR派生提示以可微方式注入代价体构建过程，把几何一致性与提示信息结合用于度量深度估计。摘要未报告具体定量结果，但该思路旨在提升复杂场景下的度量深度稳健性，为自动驾驶感知提供可迁移的跨视图增强方案。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=u34JCBCAfN](https://openreview.net/forum?id=u34JCBCAfN)
