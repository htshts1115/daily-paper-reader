---
title: "M3DOnline: Foundation-Prior Guided Monocular 3D Motion Learning for Autonomous Driving in Novel Scenes"
title_zh: M3DOnline：面向新场景自动驾驶的基础先验引导単眼三维运动学习
authors: "Han Ling, Yinghui Sun, Xian Xu, Quansen Sun, Weihao Zhang, Zhongwen Wang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=oka09rPYGR"
tags: ["query:mono-depth"]
score: 4.0
evidence: 利用语义和深渡基础模型先验进行新场景运动学习
tldr: 针对自监督归一化场景流方法过度依赖强视觉线素、在非朗伯表面和运动边界附近易失效的问题本文提出M3DOnline学习框架该方法利用语义基础模型和深渡基础模型构建伪标签生成流程并基于刚性运动假设将真实场景划分为语义片段以辅助训练摘要虽未报告具体定量结果但其目标是在新场景自动驾驶中提升稠密三维运动估计的鲁棒性该工作展示了基础模型先验在克服传统纹理匹配局限方面的潜力
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 现有自监督归一化场景流方法依赖强视觉线素在非朗伯表面和运动边界附近性能受限。
method: 利用语义和深渡基础模型生成伪标签并结合刚性运动假设划分语义片段来学习归一化场景流。
result: 摘要未给出具体实验数值但方法旨在提升新场景下非朗伯表面和运动边界的场流估计表现。
conclusion: 该工作表明基础模型先验可缓解传统纹理匹配局限为自动驾驶新場景単眼三维運動学習提供思路。
---

## Abstract
We propose M3DOnline, a learning framework for normalized scene flow (NSF). NSF represents the dense 3D motion of pixels between two frames and plays a critical role in various monocular 3D vision tasks. Existing self-supervised NSF methods heavily rely on strong visual cues, which limits their performance on non-Lambertian surfaces and around motion boundaries.
Our key insight is to leverage useful priors from foundation models to overcome the inherent limitations of texture-based matching in traditional self-supervised methods. Specifically, we design a pseudo-label generation pipeline using semantic and depth foundation models. Based on rigid motion assumptions, we divide real-world scenes into semantic segments and generate per-segment 3D motion pseudo-labels. 
To handle inevitable non-rigid regions and reduce the impact of inaccurate predictions from foundation models, we introduce a loss-based adaptive learning strategy, which filters out obvious non-rigid areas and dynamically adjusts the learning weight and region based on label quality.
Experiments show that M3DOnline significantly improves motion boundary estimation and the handling of reflective and transparent surfaces. This demonstrates the advantage of integrating foundation model priors into self-supervised scene flow learning. Code will be available.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用语义和深渡基础模型先验进行新场景运动学习。

### 2. 核心内容
针对自监督归一化场景流方法过度依赖强视觉线素、在非朗伯表面和运动边界附近易失效的问题本文提出M3DOnline学习框架该方法利用语义基础模型和深渡基础模型构建伪标签生成流程并基于刚性运动假设将真实场景划分为语义片段以辅助训练摘要虽未报告具体定量结果但其目标是在新场景自动驾驶中提升稠密三维运动估计的鲁棒性该工作展示了基础模型先验在克服传统纹理匹配局限方面的潜力。

### 3. 对应检索需求
depth foundation model for zero shot generalization in real world images。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=oka09rPYGR](https://openreview.net/forum?id=oka09rPYGR)
