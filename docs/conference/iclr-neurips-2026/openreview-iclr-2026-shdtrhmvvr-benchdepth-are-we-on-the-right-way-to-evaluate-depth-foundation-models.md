---
title: "BenchDepth: Are We on the Right Way to Evaluate Depth Foundation Models?"
title_zh: BenchDepth：我们评估深度基础模型的方式正确吗？
authors: "Zhenyu Li, Haotong Lin, Jiashi Feng, Peter Wonka, Bingyi Kang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=SHdTrhMvVr"
tags: ["query:mono-depth"]
score: 8.0
evidence: 超越几何精度评估深度基础模型的基准
tldr: 针对深度基础模型评估仍主要关注几何精度、难以反映下游实用性的问题，BenchDepth 提出新的评测基准。该基准通过深度补全、立体匹配、单目前馈三维重建、SLAM 和视觉语言空间理解五个代理任务评估模型。作者对八个先进深度基础模型进行基准测试，提供补充传统指标的实际效用信息，有助于更全面地衡量深度基础模型在真实应用中的价值。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 深度基础模型评估仍主要关注几何精度，而下游任务更依赖深度作为引导，现有评测不足。
method: 提出 BenchDepth 基准，通过深度补全、立体匹配、三维重建、SLAM 和空间理解五个代理任务评估。
result: 对八个先进深度基础模型进行测试，提供补充传统几何指标的实际效用信息。
conclusion: 为更全面评估深度基础模型的真实应用价值提供了新基准。
---

## Abstract
Depth estimation is a fundamental task in computer vision with diverse applications. Recent advancements in deep learning have led to powerful depth foundation models (DFMs), yet their evaluation remains focused merely on geometry accuracy. Given the fact that downstream tasks increasingly rely on depth as guidance, we present BenchDepth, a new benchmark that evaluates DFMs through five carefully selected proxy tasks: depth completion, stereo matching, monocular feed-forward 3D scene reconstruction, SLAM, and vision-language spatial understanding. Our approach assesses DFMs based on their practical utility in real-world applications and provides complementary information to traditional benchmarks. We benchmark eight state-of-the-art DFMs and provide an in-depth analysis of key findings and observations. Interestingly, our results reveal discrepancies between rankings on traditional geometric benchmarks and those on downstream tasks, suggesting that existing evaluation protocols do not fully capture the practical effectiveness of DFMs. This underscores the importance of BenchDepth as a complementary benchmark, bridging the gap between geometry-centric metrics and application-driven evaluation.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
超越几何精度评估深度基础模型的基准。

### 2. 核心内容
针对深度基础模型评估仍主要关注几何精度、难以反映下游实用性的问题，BenchDepth 提出新的评测基准。该基准通过深度补全、立体匹配、单目前馈三维重建、SLAM 和视觉语言空间理解五个代理任务评估模型。作者对八个先进深度基础模型进行基准测试，提供补充传统指标的实际效用信息，有助于更全面地衡量深度基础模型在真实应用中的价值。

### 3. 对应检索需求
depth foundation model。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=SHdTrhMvVr](https://openreview.net/forum?id=SHdTrhMvVr)
