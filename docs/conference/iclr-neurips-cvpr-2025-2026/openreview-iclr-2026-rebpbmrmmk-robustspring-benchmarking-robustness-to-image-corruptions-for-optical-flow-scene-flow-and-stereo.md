---
title: "RobustSpring: Benchmarking Robustness to Image Corruptions for Optical Flow, Scene Flow and Stereo"
title_zh: RobustSpring：面向光流、场景流与立体视觉的图像损坏鲁棒性基准测试
authors: "Victor Oei, Jenny Schmalfuss, Lukas Mehl, Madlen Bartsch, Shashank Agnihotri, Margret Keuper, Andreas Bulling, Andres Bruhn"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=RebPBMrMmk"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 立体深度模型对图像损坏鲁棒性的基准测试
tldr: 现有光流、场景流与立体视觉基准多关注精度，缺乏对噪声、雨雾等图像损坏的鲁棒性评估。RobustSpring在Spring高分辨率数据上以时间、立体与深度一致的方式施加20种损坏，构建2万张损坏图像。该基准可系统评测立体深度等模型的鲁棒性并揭示其真实场景脆弱性，为立体视觉鲁棒性研究提供标准化评测平台。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有立体与光流基准主要衡量精度，缺少对真实图像损坏的鲁棒性量化评估。
method: 在Spring数据集上以立体、时间与深度一致方式施加20种图像损坏，构建2万张损坏图像的基准。
result: 形成包含2万张损坏图像的评测集，可系统评估光流、场景流和立体模型的鲁棒性。
conclusion: 为立体视觉模型在真实图像扰动下的鲁棒性评估提供了标准化基准与工具。
---

## Abstract
Standard benchmarks for optical flow, scene flow, and stereo vision algorithms generally focus on model accuracy rather than robustness to image corruptions like noise or rain. Hence, the resilience of models to such real-world perturbations is largely unquantified. To address this, we present RobustSpring, a comprehensive dataset and benchmark for evaluating robustness to image corruptions for optical flow, scene flow, and stereo models. RobustSpring applies 20 different image corruptions, including noise, blur, color changes, quality degradations, and weather distortions, in a time-, stereo-, and depth-consistent manner to the high-resolution Spring dataset, creating a suite of 20,000 corrupted images that reflect challenging conditions. RobustSpring enables comparisons of model robustness via a new corruption robustness metric. Integration with the Spring benchmark enables public two-axis evaluations of both accuracy and robustness. We benchmark a curated selection of initial models, observing that robustness varies widely by corruption type and experimentally show that evaluations on RobustSpring indicate real-world robustness. RobustSpring is a new computer vision benchmark that treats robustness as a first-class citizen to foster models that combine accuracy with resilience.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
立体深度模型对图像损坏鲁棒性的基准测试。

### 2. 核心内容
现有光流、场景流与立体视觉基准多关注精度，缺乏对噪声、雨雾等图像损坏的鲁棒性评估。RobustSpring在Spring高分辨率数据上以时间、立体与深度一致的方式施加20种损坏，构建2万张损坏图像。该基准可系统评测立体深度等模型的鲁棒性并揭示其真实场景脆弱性，为立体视觉鲁棒性研究提供标准化评测平台。

### 3. 对应检索需求
dual-camera depth。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=RebPBMrMmk](https://openreview.net/forum?id=RebPBMrMmk)
