---
title: A Wavelet-based Stereo Matching Framework for Solving Frequency Convergence Inconsistency
title_zh: 一种解决频率收敛不一致的基于小波的立体匹配框架
authors: "Xiaobao Wei, Jiawei Liu, Dongbo Yang, Junda Cheng, Changyong Shu, Wei Wang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=SHAmQVifzK"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 迭代立体匹配通过低频分支细化弱纹理区域
tldr: 针对迭代立体匹配中高频细节与低频弱纹理区域收敛不一致的问题，本文提出即插即用的小波立体匹配框架 Wavelet-Stereo。该方法设计高低频双分支，高频分支快速捕捉细节上下文，低频分支在迭代中逐步细化弱纹理区域，并通过高频保持更新算子实现交互。该框架可同步优化两类频率分量的视差预测，为提升弱纹理场景的立体深度估计提供通用模块。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 迭代立体匹配中不同频率分量收敛不一致，导致细节与弱纹理区域难以同步优化。
method: 提出即插即用的小波立体模块，采用高低频双分支分别捕捉细节和细化弱纹理区域，并通过高频保持更新算子交互。
result: 摘要未给出具体数值，但该框架旨在同步优化高频细节与低频弱纹理区域的视差预测。
conclusion: 为迭代立体匹配提供频率收敛视角的通用模块，有助于提升弱纹理场景的深度估计质量。
---

## Abstract
Through an in-depth analysis the underlying cause of the limited performance in iterative stereo matching methods: \textbf{frequency convergence inconsistency}, we propose a novel plug-and-play module named Wavelet-Stereo for this inherent flaw. Specifically, we first summarize the convergence characteristics of distinct frequency components and designed a specialized dual-branch architecture. 
The high-frequency branch rapidly captures detailed context by a unet, while the low-frequency branch progressively refines the textureless regions throughout the iteration. 
These two branches interact via a carefully designed high-frequency preservation update operator and predict the disparity, achieving synchronous optimization of both high and low frequency regions. 
Extensive experiments demonstrate that our Wavelet-Stereo outperforms the state-of-the-art methods and ranks $1^{st}$ on SceneFlow, ETH3D, KITTI 2015 and KITTI 2012 online leaderboards for almost all metrics. Our work not only uncovers the phenomenon of frequency convergence inconsistency for the first time, but also provides an effective solution and paves the way for new research directions in stereo matching.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
迭代立体匹配通过低频分支细化弱纹理区域。

### 2. 核心内容
针对迭代立体匹配中高频细节与低频弱纹理区域收敛不一致的问题，本文提出即插即用的小波立体匹配框架 Wavelet-Stereo。该方法设计高低频双分支，高频分支快速捕捉细节上下文，低频分支在迭代中逐步细化弱纹理区域，并通过高频保持更新算子实现交互。该框架可同步优化两类频率分量的视差预测，为提升弱纹理场景的立体深度估计提供通用模块。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=SHAmQVifzK](https://openreview.net/forum?id=SHAmQVifzK)
