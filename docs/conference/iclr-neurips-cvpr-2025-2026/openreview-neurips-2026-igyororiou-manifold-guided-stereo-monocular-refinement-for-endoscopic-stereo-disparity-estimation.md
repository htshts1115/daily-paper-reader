---
title: Manifold-Guided Stereo-Monocular Refinement for Endoscopic Stereo Disparity Estimation
title_zh: 流形引导的双目-单目细化用于内窥镜双目视差估计
authors: "Jiewen Yang, Yi Zhong, Bin Pu, Xingbo Dong, Ming Zheng, Qika Lin, Kai He, Xuechen Zhang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=iGyOrOrioU"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 双目视差细化处理弱纹理、遮挡与高光区域
tldr: 内窥镜双目匹配在弱纹理、高光、遮挡和形变区域难以获得可靠对应点。现有双目与双目-单目方法将单目先验作为全局特征或独立候选，细化时未评估当前匹配的局部支持度，可能强化错误对应。本文提出流形引导的双目-单目细化方法，依据局部匹配支持度更新视差。该方法面向困难区域提升视差估计鲁棒性，为医疗双目三维感知提供改进思路。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 内窥镜双目匹配在弱纹理、高光、遮挡与形变相邻区域容易产生不可靠对应。
method: 提出流形引导的双目-单目细化框架，在细化时评估当前匹配的局部支持度以抑制错误更新。
result: 摘要未给出具体数值，但方法面向困难区域改进视差细化，避免单目先验覆盖可靠度量匹配。
conclusion: 通过局部支持度引导单目先验融合，为内窥镜稠密双目视差估计提供更稳健的细化策略。
---

## Abstract
Dense stereo disparity estimation provides the geometric basis for 3D perception in computer-assisted endoscopy. Endoscopic stereo matching is difficult because reliable tissue correspondences often appear next to weak-texture, specular, occluded, or deformed regions within the same frame. Existing stereo and stereo-monocular methods improve cost aggregation or introduce monocular priors, but they often treat monocular guidance as a global feature source or an independently predicted candidate. Without evaluating the local support of the current stereo match during refinement, the update can reinforce corrupted correspondences in ambiguous regions or allow monocular priors to override reliable metric matches. To tackle these problems, we introduce Manifold-Stereo, a reliability-gated latent-flow framework for endoscopic stereo disparity estimation. The method refines a monocular disparity candidate through a conditional latent residual flow on an image-aligned correction space induced by stereo cost-volume geometry, then calibrates the corrected candidate to the current stereo disparity scale. A geometric consistency gate computed from left-right feature alignment regulates the candidate contribution during recurrent refinement, preserving stereo estimates in well-matched regions while supplying monocular context where local matching is ambiguous. Experiments on in-domain SCARED and zero-shot SERV-CT and Hamlyn show strong average disparity accuracy and competitive thresholded outlier rates against recent stereo and endoscopic baselines.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
双目视差细化处理弱纹理、遮挡与高光区域。

### 2. 核心内容
内窥镜双目匹配在弱纹理、高光、遮挡和形变区域难以获得可靠对应点。现有双目与双目-单目方法将单目先验作为全局特征或独立候选，细化时未评估当前匹配的局部支持度，可能强化错误对应。本文提出流形引导的双目-单目细化方法，依据局部匹配支持度更新视差。该方法面向困难区域提升视差估计鲁棒性，为医疗双目三维感知提供改进思路。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=iGyOrOrioU](https://openreview.net/forum?id=iGyOrOrioU)
