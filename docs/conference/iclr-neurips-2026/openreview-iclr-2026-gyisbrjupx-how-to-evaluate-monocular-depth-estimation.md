---
title: How to evaluate monocular depth estimation?
title_zh: 如何评估单目深度估计？
authors: "Siyang Wu, Jack Nugent, Willow Yang, Jia Deng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=GyIsbRjUpx"
tags: ["query:mono-depth"]
score: 7.0
evidence: 针对单目深度估计评测指标的定量分析
tldr: 单目深度估计进展迅速，但现有评测指标缺乏标准化，其敏感性与权衡关系尚不明确。本文对现有指标在真值受多种扰动时的敏感性进行定量分析并与人类判断对比，发现这些指标对平面起伏等曲率扰动严重不敏感。为此作者提出基于相对表面法向的新指标，并配套深度可视化工具与复合指标构建方法，为更可靠地评估单目深度模型提供了依据。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目深度估计评测缺乏标准化，现有指标数量庞杂且行为与权衡未被充分理解。
method: 定量分析现有指标对真值扰动的敏感性并与人类判断对比，提出基于相对表面法向的新指标及可视化与复合指标工具。
result: 分析显示现有指标对平面起伏等曲率扰动严重欠敏感，新指标能够更敏感地反映此类几何误差。
conclusion: 该工作为单目深度估计提供了更原则化的评测指标与工具，有助于统一并改进该任务的评价标准。
---

## Abstract
Monocular depth estimation is an important task with rapid progress, but how to evaluate it remains an open question, as evidenced by a lack of standardization in existing literature and an unhelpfully large selection of evaluation metrics whose trade-offs and behaviors are not well understood. This paper contributes a novel, quantitative analysis of existing metrics in terms of their sensitivity to various types of perturbations of ground truth, emphasizing comparison to human judgment. Our analysis reveals that existing metrics are severely under-sensitive to curvature perturbation such as making flat surfaces wavy. To remedy this, we introduce a new metric based on relative surface normals, along with new depth visualization tools and a principled method to create composite metrics with better human alignment. All code, data, and tools will be open-sourced.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
针对单目深度估计评测指标的定量分析。

### 2. 核心内容
单目深度估计进展迅速，但现有评测指标缺乏标准化，其敏感性与权衡关系尚不明确。本文对现有指标在真值受多种扰动时的敏感性进行定量分析并与人类判断对比，发现这些指标对平面起伏等曲率扰动严重不敏感。为此作者提出基于相对表面法向的新指标，并配套深度可视化工具与复合指标构建方法，为更可靠地评估单目深度模型提供了依据。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=GyIsbRjUpx](https://openreview.net/forum?id=GyIsbRjUpx)
