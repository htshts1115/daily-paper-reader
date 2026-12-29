---
title: "DepthMaster: Unified Monocular Depth Estimation for Perspective and Panoramic Images"
title_zh: DepthMaster：面向透视与全景图像的统一单目深度估计
authors: "Pengfei Wang, Shihao Wang, liyi chen, Zhiyuan Ma, Guowen Zhang, Lei Zhang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=o6YcOXGpEx"
tags: ["query:mono-depth"]
score: 9.0
evidence: 面向透视与全景相机的统一泛化单目度量深度估计
tldr: 针对现有单目深度估计方法通常只适配特定相机、难以在窄视场透视图像和360度全景图像上同时输出泛化度量深度的问题，本文提出统一的DepthMaster框架。该方法不依赖专门网络学习球面畸变，而是重新建模透视与全景之间的几何差异，并缓解带度量标注的全景数据稀缺难题。摘要表明该框架面向跨相机类型的广义度量深度估计，为真实多相机场景中的统一单目深度感知提供了新思路。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有单目深度估计方法多针对特定相机类型设计，难以在透视图像和360度全景图像上同时获得泛化良好的度量深度。
method: 提出DepthMaster统一度量深度估计框架，不采用专门网络学习球面畸变，而是重新建模跨相机的几何差异并应对全景标注稀缺问题。
result: 摘要未给出具体数值结果，但声称该框架能够在不同视场和相机设置下输出更泛化的度量深度的能力。
conclusion: 该工作为跨透视与全景场景的统一单目度量深度估计提供了新框架，有助于提升真实多相机环境下的深度融合能力。
---

## Abstract
While monocular depth estimation has achieved significant progress, achieving generalized metric depth estimation for both narrow field-of-view (FoV) perspectives and $360^\circ$ panoramas remains an unsolved challenge. Existing methods are often tailored to specific camera types and struggle to produce accurate metric depth that generalizes across diverse settings. This limitation stems from two key challenges: the inherent geometric discrepancy between perspective and panoramic cameras, and the scarcity of panoramic training data with metric annotations. In this work, we introduce \textbf{DepthMaster}, a unified metric depth estimation framework. Rather than employing specialized networks to learn spherical distortions, we reformulate the problem by decomposing panoramic images into overlapping perspective patches.  Crucially, distinct from prior projection-based methods that rely on ad-hoc architectural modifications to handle boundaries, we introduce a novel Correspondence Consistency Loss (CCL) and inject virtual projection cameras as geometric priors, allowing us to seamlessly stitch the patches while avoiding specialized operators and keeping the backbone largely compatible with standard Transformer designs. This strategy also resolves the geometric differences by unifying all inputs into a canonical perspective representation, and effectively circumvents data scarcity by directly unlocking powerful metric priors from vast perspective datasets. Trained on a mixed dataset that contains only one panorama dataset, DepthMaster achieves state-of-the-art zero-shot performance on 13 diverse datasets, outperforming not only universal methods but also leading specialist models in both perspective and panoramic domains. The code and models of DepthMaster will be released.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向透视与全景相机的统一泛化单目度量深度估计。

### 2. 核心内容
针对现有单目深度估计方法通常只适配特定相机、难以在窄视场透视图像和360度全景图像上同时输出泛化度量深度的问题，本文提出统一的DepthMaster框架。该方法不依赖专门网络学习球面畸变，而是重新建模透视与全景之间的几何差异，并缓解带度量标注的全景数据稀缺难题。摘要表明该框架面向跨相机类型的广义度量深度估计，为真实多相机场景中的统一单目深度感知提供了新思路。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=o6YcOXGpEx](https://openreview.net/forum?id=o6YcOXGpEx)
