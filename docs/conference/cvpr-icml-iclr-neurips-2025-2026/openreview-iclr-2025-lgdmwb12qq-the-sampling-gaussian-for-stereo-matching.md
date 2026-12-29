---
title: The Sampling-Gaussian for stereo matching
title_zh: 用于立体匹配的采样高斯方法
authors: "Baiyu Pan, jichao jiao, BowenYao, Jianxin Pang, Jun Cheng"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=lGDmwb12Qq"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 立体匹配视差回归方法，可迁移到双摄立体深度估计
tldr: 针对神经网络立体匹配中soft-argmax训练易产生多峰视差分布、影响回归精度的问题，论文提出Sampling-Gaussian替代方案。该方法将训练过程解释为向量空间距离最小化，结合L1损失与余弦相似度约束视差分布，从而在不增加推理时间的前提下提升匹配精度。作为通用立体匹配视差回归模块，它可迁移到双摄深度估计流程中，为高效稳定的双目匹配提供方法基础。
source: ICLR-2025-Rejected-Public
selection_source: conference_retrieval
motivation: 基于soft-argmax的立体匹配网络容易预测多峰视差分布，限制视差回归精度。
method: 提出Sampling-Gaussian替代soft-argmax，并采用L1损失与余弦相似度联合训练。
result: 在不增加推理时间的情况下提高了立体匹配视差精度。
conclusion: 为神经立体匹配提供更稳定且高效的视差回归训练方法。
---

## Abstract
The soft-argmax operation is widely adopted in neural network-based stereo matching methods to enable differentiable regression of disparity. However, networks trained with soft-argmax tend to predict multimodal probability distributions due to the absence of explicit constraints on the shape of the distribution. Previous methods leveraged Laplacian distributions and cross-entropy for training but failed to effectively improve accuracy and even increased the network's processing time. In this paper, we propose a novel method called Sampling-Gaussian as a substitute for soft-argmax. It improves accuracy without increasing inference time. We innovatively interpret the training process as minimizing the distance in vector space and propose a combined loss of L1 loss and cosine similarity loss. We leveraged the normalized discrete Gaussian distribution for supervision. Moreover, we identified two issues in previous methods and proposed extending the disparity range and employing bilinear interpolation as solutions. We have conducted comprehensive experiments to demonstrate the superior performance of our Sampling-Gaussian method. The experimental results prove that we have achieved better accuracy on five baseline methods across four datasets. Moreover, we have achieved significant improvements on small datasets and models with weaker generalization capabilities. Our method is easy to implement, and the code is available online.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
立体匹配视差回归方法，可迁移到双摄立体深度估计。

### 2. 核心内容
针对神经网络立体匹配中soft-argmax训练易产生多峰视差分布、影响回归精度的问题，论文提出Sampling-Gaussian替代方案。该方法将训练过程解释为向量空间距离最小化，结合L1损失与余弦相似度约束视差分布，从而在不增加推理时间的前提下提升匹配精度。作为通用立体匹配视差回归模块，它可迁移到双摄深度估计流程中，为高效稳定的双目匹配提供方法基础。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：ICLR-2025-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=lGDmwb12Qq](https://openreview.net/forum?id=lGDmwb12Qq)
