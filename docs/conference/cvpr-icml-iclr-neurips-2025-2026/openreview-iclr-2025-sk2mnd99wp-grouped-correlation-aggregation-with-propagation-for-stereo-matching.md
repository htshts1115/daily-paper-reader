---
title: Grouped Correlation Aggregation with Propagation for Stereo Matching
title_zh: 用于立体匹配的分组相关聚合与传播
authors: "Boning Zhang, Zekai Xu, Zhezhi He, Hongzi Zhu, Yan Li, Limin Xiao, Weifeng Zhang"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Sk2mND99Wp"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 高效立体匹配与相关性聚合改进
tldr: 针对迭代优化立体匹配中单次迭代效率低、相关性体积利用不足的问题，本文提出分组相关性聚合与传播方法，从传统立体匹配思想中汲取结构先验。该方法设计高效更新器，并引入分组窗口平移机制和基于半全局匹配的轮廓感知聚合。实验表明，该方法在零样本泛化上优于现有方法，并在ETH3D基准上排名第一，说明合理的相关性聚合与传播策略能同时提升匹配效率与跨数据集泛化能力。
source: ICLR-2025-Public
selection_source: conference_retrieval
motivation: 迭代优化立体匹配虽精度高、速度快，但仍存在迭代效率低和相关性体积利用率不足的问题。
method: 提出分组相关聚合与传播方法，设计高效更新器，并引入分组窗口平移机制和基于半全局匹配的轮廓感知聚合。
result: 该方法在零样本泛化评测中优于现有方法并在ETH3D基准排名第一，同时改善单次迭代优化效率与相关体积利用。
conclusion: 说明借鉴传统立体匹配思想设计更新器与聚合策略，可同时提升迭代效率、泛化性和匹配精度。
---

## Abstract
Iterative optimization-based methods have dominated the field of stereo matching with extraordinary precision and speed. However, these methods still suffer from low iteration efficiency and insufficient correlation volume with low utilization rates. 
As the countermeasure, we propose grouped correlation aggregation with propagation,  a novel stereo matching method inspired by traditional methods. 
We design an efficient updater to improve the performance of single iteration optimization. To alleviate the problems of correlation volume, a novel grouped window shifting mechanism and a contour-aware aggregation modified from semi-global matching (SGM) have been introduced. Our method outperforms all methods in zero-shot generalization and ranks 1st on ETH3D among published works. 
Additionally, we conducted targeted inference optimization on the video stream and demonstrated the improvement in frame rate without sacrificing accuracy through experiments on the simulator. 
Finally, a real-world binocular system is deployed to qualitatively demonstrate the practicality of our method.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
高效立体匹配与相关性聚合改进。

### 2. 核心内容
针对迭代优化立体匹配中单次迭代效率低、相关性体积利用不足的问题，本文提出分组相关性聚合与传播方法，从传统立体匹配思想中汲取结构先验。该方法设计高效更新器，并引入分组窗口平移机制和基于半全局匹配的轮廓感知聚合。实验表明，该方法在零样本泛化上优于现有方法，并在ETH3D基准上排名第一，说明合理的相关性聚合与传播策略能同时提升匹配效率与跨数据集泛化能力。

### 3. 对应检索需求
lightweight stereo matching for real time depth estimation on mobile devices。

### 4. 来源与原文
- Source：ICLR-2025-Public
- OpenReview：[https://openreview.net/forum?id=Sk2mND99Wp](https://openreview.net/forum?id=Sk2mND99Wp)
