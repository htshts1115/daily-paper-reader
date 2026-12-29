---
title: Radar-Guided Polynomial Fitting for Metric Depth Estimation
title_zh: 雷达引导的多项式拟合度量深度估计
authors: "Patrick Rim, Hyoungseob Park, Vadim Ezhov, Changil Jeffrey Moon, Alex Wong"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=MlHnpsBok3"
tags: ["query:mono-depth"]
score: 8.0
evidence: 利用雷达引导的多项式拟合将无尺度单目深度预测转换为度量深度
tldr: 预训练单目深度模型虽能推断局部深度结构，但不同物体或区域之间常存在尺度错位，仅靠线性缩放难以恢复度量深度。本文提出 POLAR，利用廉价且常见的雷达数据预测多项式系数，对无尺度深度预测进行自适应调整。该方法无需复杂架构或昂贵传感器，即可把单目深度预测转换为度量深度图。实验表明多项式拟合能更灵活地校正多区域错位，为低成本度量深度估计提供了实用方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 预训练单目深度模型能推断局部结构，却常在不同区域间产生尺度错位，线性缩放不足以恢复度量深度。
method: 提出 POLAR，用雷达数据预测多项式系数，对无尺度单目深度预测进行自适应多项式拟合以生成度量深度图。
result: 该方法无需复杂架构或昂贵传感器，即可校正多区域深度错位并有效恢复度量深度。
conclusion: POLAR 为利用廉价雷达把单目深度预测转化为度量深度提供了简洁有效的途径。
---

## Abstract
We propose POLAR, a novel radar-guided depth estimation method that introduces polynomial fitting to efficiently transform scaleless depth predictions from pretrained monocular depth estimation (MDE) models into metric depth maps. Unlike existing approaches that rely on complex architectures or expensive sensors, our method is grounded in a fundamental insight: although MDE models often infer reasonable local depth structure within each object or local region, they may misalign these regions relative to one another, making a linear scale and shift (affine) transformation insufficient given three or more of these regions. To address this limitation, we use polynomial coefficients predicted from cheap, ubiquitous radar data to adaptively adjust depth predictions non-uniformly across depth ranges. In this way, POLAR generalizes beyond affine transformations and is able to correct such misalignments by introducing inflection points. Importantly, our polynomial fitting framework preserves structural consistency through a novel training objective that enforces local monotonicity via first-derivative regularization. POLAR achieves state-of-the-art performance across three datasets, outperforming existing methods by an average of 24.9% in MAE and 33.2% in RMSE, while also achieving state-of-the-art efficiency in terms of latency and computational cost.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用雷达引导的多项式拟合将无尺度单目深度预测转换为度量深度。

### 2. 核心内容
预训练单目深度模型虽能推断局部深度结构，但不同物体或区域之间常存在尺度错位，仅靠线性缩放难以恢复度量深度。本文提出 POLAR，利用廉价且常见的雷达数据预测多项式系数，对无尺度深度预测进行自适应调整。该方法无需复杂架构或昂贵传感器，即可把单目深度预测转换为度量深度图。实验表明多项式拟合能更灵活地校正多区域错位，为低成本度量深度估计提供了实用方案。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=MlHnpsBok3](https://openreview.net/forum?id=MlHnpsBok3)
