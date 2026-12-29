---
title: "Cost Volume Meets Prompt: Enhancing MVS with Prompts for Autonomous Driving"
title_zh: 代价体遇上提示：利用提示增强面向自动驾驶的多视角立体
authors: "Qihao Sun, Jiarun Liu, Ziqian Ni, Jianyun Xu, Sheng Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=u34JCBCAfN"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 提示增强MVS代价体以处理弱视差和弱纹理区域
tldr: 针对自动驾驶度量深度估计中多视角立体在弱视差和弱纹理区域失效、稀疏激光提示又含噪声与投影错位的问题，Prompt-MVS提出跨视角提示增强框架。该方法通过可微方式将激光雷达提示注入代价体构建过程，以融合几何一致性与提示信息。实验面向自动驾驶场景，旨在提升大尺度范围和多样光照下的深度质量，为MVS与稀疏提示结合提供新途径。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 多视角立体在弱视差和弱纹理区域失效，而稀疏激光提示存在噪声与投影错位。
method: 提出Prompt-MVS，将激光雷达提示以可微方式注入代价体构建进行跨视角增强。
result: 面向自动驾驶场景提升度量深度估计，缓解大范围与多样光照下的失真。
conclusion: 为融合稀疏提示与多视角几何的度量深度估计提供了有效框架。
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
提示增强MVS代价体以处理弱视差和弱纹理区域。

### 2. 核心内容
针对自动驾驶度量深度估计中多视角立体在弱视差和弱纹理区域失效、稀疏激光提示又含噪声与投影错位的问题，Prompt-MVS提出跨视角提示增强框架。该方法通过可微方式将激光雷达提示注入代价体构建过程，以融合几何一致性与提示信息。实验面向自动驾驶场景，旨在提升大尺度范围和多样光照下的深度质量，为MVS与稀疏提示结合提供新途径。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=u34JCBCAfN](https://openreview.net/forum?id=u34JCBCAfN)
