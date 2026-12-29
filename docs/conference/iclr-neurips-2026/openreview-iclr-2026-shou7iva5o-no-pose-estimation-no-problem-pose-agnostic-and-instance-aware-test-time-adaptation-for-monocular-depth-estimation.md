---
title: "No Pose Estimation? No Problem: Pose-Agnostic and Instance-Aware Test-Time Adaptation for Monocular Depth Estimation"
title_zh: 没有位姿估计？没问题：面向单目深度估计的姿态无关且实例感知测试时自适应
authors: "Mingyu sung, Hyeonmin Choe, Il-Min Kim, Sangseok Yun, Jae-Mo Kang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=ShOu7IvA5O"
tags: ["query:mono-depth"]
score: 9.0
evidence: 面向单目深度估计的姿态无关实例感知测试时自适应
tldr: 针对单目深度估计模型在真实动态环境中部署时易受域偏移影响、现有测试时自适应方法效果有限的问题，本文提出姿态无关且实例感知的测试时自适应方法。该方法不依赖位姿估计，并在实例层面进行自适应，以提升模型在多样环境中的鲁棒性。该工作为单目深度估计的域适应提供了更实用的方案，有助于模型在真实场景中稳定部署。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目深度估计模型在真实动态环境中常面临域偏移，现有测试时自适应方法效果有限。
method: 提出姿态无关且实例感知的测试时自适应方法，不依赖位姿估计并在实例层面调整模型。
result: 提升单目深度估计模型在多样动态真实环境中的鲁棒性和适应性。
conclusion: 为单目深度估计的实际部署提供了更实用的测试时域适应方案。
---

## Abstract
Monocular depth estimation (MDE), inferring pixel-level depths in single RGB images from a monocular camera, plays a crucial and pivotal role in a variety of AI applications demanding a three-dimensional (3D) topographical scene. In the real-world scenarios, MDE models often need to be deployed in environments with different conditions from those for training. Test-time (domain) adaptation (TTA) is one of the compelling and practical approaches to address the issue. Although there have been notable advancements in TTA for MDE, particularly in a self-supervised manner, existing methods are still ineffective and problematic when applied to diverse and dynamic environments. To break through this challenge, we propose a novel and high-performing TTA framework for MDE, named PITTA. Our approach incorporates two key innovative strategies: (i) pose-agnostic TTA paradigm for MDE and (ii) instance-aware image masking. Specifically, PITTA enables highly effective TTA on a pretrained MDE network in a pose-agnostic manner without resorting to any camera pose information. Besides, our instance-aware masking strategy extracts instance-wise masks for dynamic objects (e.g., vehicles, pedestrians, etc.) from a segmentation mask produced by a pretrained panoptic segmentation network, by removing static objects including background components. These masks serve as informative and useful cues for MDE during TTA and are used to selectively mask the depth map (i.e., output of the MDE network). To further boost performance, we also present a simple yet effective edge extraction methodology for the input image (i.e., a single monocular image) and depth map. Based upon these strategies, we develop a powerful TTA strategy for the MDE network by introducing and balancing two customized loss functions, namely, depth-refining loss and edge-guided loss. Extensive experimental evaluations on DrivingStereo and Waymo datasets with varying environmental conditions demonstrate that our proposed framework, PITTA, surpasses the existing state-of-the-art techniques with remarkable performance improvements in MDE during TTA. Code is provided as supplementary material.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向单目深度估计的姿态无关实例感知测试时自适应。

### 2. 核心内容
针对单目深度估计模型在真实动态环境中部署时易受域偏移影响、现有测试时自适应方法效果有限的问题，本文提出姿态无关且实例感知的测试时自适应方法。该方法不依赖位姿估计，并在实例层面进行自适应，以提升模型在多样环境中的鲁棒性。该工作为单目深度估计的域适应提供了更实用的方案，有助于模型在真实场景中稳定部署。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=ShOu7IvA5O](https://openreview.net/forum?id=ShOu7IvA5O)
