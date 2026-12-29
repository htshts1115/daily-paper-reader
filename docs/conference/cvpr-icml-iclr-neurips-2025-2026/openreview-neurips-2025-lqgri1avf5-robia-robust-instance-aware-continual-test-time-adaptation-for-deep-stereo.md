---
title: "RobIA: Robust Instance-aware Continual Test-time Adaptation for Deep Stereo"
title_zh: RobIA：面向深度立体的鲁棒实例感知持续测试时自适应
authors: "Jueun Ko, Hyewon Park, Hyesong Choi, Dongbo Min"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=LqgRi1avf5"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 面向域偏移的鲁棒立体深度持续测试时自适应
tldr: 针对真实环境中立体深度估计面临动态域偏移、稀疏或不可靠监督以及密集真值获取成本高的问题，论文提出RobIA持续测试时自适应框架。该方法引入注意力激发混合专家模块，通过轻量自注意力动态路由输入到冻结专家，实现实例感知的鲁棒适配。该工作面向持续变化的部署环境提升深度立体模型的适应性，为真实场景立体深度估计提供鲁棒性支持。
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: 真实场景立体深度估计受动态域偏移、稀疏监督和密集真值获取成本高困扰。
method: 提出注意力激发混合专家模块，通过轻量自注意力动态路由输入到冻结专家实现实例感知适配。
result: 在持续变化的部署环境中提升深度立体模型的适应性与鲁棒性。
conclusion: 为真实场景立体深度估计提供持续测试时自适应框架。
---

## Abstract
Stereo Depth Estimation in real-world environments poses significant challenges due to dynamic domain shifts, sparse or unreliable supervision, and the high cost of acquiring dense ground-truth labels. While recent Test-Time Adaptation (TTA) methods offer promising solutions, most rely on static target domain assumptions and input-invariant adaptation strategies, limiting their effectiveness under continual shifts. In this paper, we propose RobIA, a novel Robust, Instance-Aware framework for Continual Test-Time Adaptation (CTTA) in stereo depth estimation. RobIA integrates two key components: (1) Attend-and-Excite Mixture-of-Experts (AttEx-MoE), a parameter-efficient module that dynamically routes input to frozen experts via lightweight self-attention mechanism tailored to epipolar geometry, and (2) Robust AdaptBN Teacher, a PEFT-based teacher model that provides dense pseudo-supervision by complementing sparse handcrafted labels. 
This strategy enables input-specific flexibility, broad supervision coverage, improving generalization under domain shift. Extensive experiments demonstrate that RobIA achieves superior adaptation performance across dynamic target domains while maintaining computational efficiency.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向域偏移的鲁棒立体深度持续测试时自适应。

### 2. 核心内容
针对真实环境中立体深度估计面临动态域偏移、稀疏或不可靠监督以及密集真值获取成本高的问题，论文提出RobIA持续测试时自适应框架。该方法引入注意力激发混合专家模块，通过轻量自注意力动态路由输入到冻结专家，实现实例感知的鲁棒适配。该工作面向持续变化的部署环境提升深度立体模型的适应性，为真实场景立体深度估计提供鲁棒性支持。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=LqgRi1avf5](https://openreview.net/forum?id=LqgRi1avf5)
