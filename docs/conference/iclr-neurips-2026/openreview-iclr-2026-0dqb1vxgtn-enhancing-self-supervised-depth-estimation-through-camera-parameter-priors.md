---
title: Enhancing Self-Supervised Depth Estimation Through Camera Parameter Priors
title_zh: 通过相机参数先验增强自监督深度估计
authors: "Jinchang Zhang, Xue Iuan Wong, Guoyu Lu"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=0DqB1vxGTn"
tags: ["query:mono-depth"]
score: 9.0
evidence: 结合相机内外参先验的自监督单目深度估计
tldr: 自监督单目深度估计无需深度标签即可从图像序列学习三维信息，但仍存在尺度不确定问题，常需真实深度标定。现有深度学习方法主要依赖图像间关系训练网络，忽略了相机本身提供的物理先验信息。本文从相机物理原理出发，将相机内外参数所蕴含的深度信息引入自监督训练，以缓解尺度歧义。该工作为无标签条件下的尺度一致深度估计提供了新思路。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 自监督单目深度估计存在尺度不确定问题，且现有方法忽略了相机自身先验。
method: 依据相机物理原理，将内外参数蕴含的深度信息融入自监督网络训练。
result: 借助相机参数先验缓解尺度问题，减少对真实深度标定的依赖。
conclusion: 相机参数先验是提升自监督单目深度估计尺度一致性的有效信息源。
---

## Abstract
Depth estimation is a key topic in the field of computer vision. Self-supervised monocular depth estimation offers a powerful method to extract 3D scene information from a single camera image, allowing training on arbitrary image sequences without the need for depth labels. However, monocular unsupervised depth estimation still cannot address the issue of scale and often requires ground-truth depth data for calibration.
In the deep learning era, existing methods primarily rely on relationships between images to train unsupervised neural networks, often overlooking the foundational information provided by the camera itself. In fact, based on physical principles, the camera’s intrinsic and extrinsic parameters can be used to calculate depth information for the ground and related areas and extend it from planar regions to full scene depth. To make full use of scene depth, even in the presence of errors, we introduce a contrastive learning self-supervised framework. This framework consists of two networks with the same structure: the Anchor network and the Target network. The predictions from the Anchor network are used as pseudo-labels for training the Target network. Depth reliability is determined by entropy, dividing the predicted depth into positive and negative samples to maximize the use of physical depth information, and effectively enhance the depth estimation accuracy.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
结合相机内外参先验的自监督单目深度估计。

### 2. 核心内容
自监督单目深度估计无需深度标签即可从图像序列学习三维信息，但仍存在尺度不确定问题，常需真实深度标定。现有深度学习方法主要依赖图像间关系训练网络，忽略了相机本身提供的物理先验信息。本文从相机物理原理出发，将相机内外参数所蕴含的深度信息引入自监督训练，以缓解尺度歧义。该工作为无标签条件下的尺度一致深度估计提供了新思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=0DqB1vxGTn](https://openreview.net/forum?id=0DqB1vxGTn)
