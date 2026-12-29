---
title: "ROSE: Reduced Overhead Stereo Event-Intensity Depth Estimation"
title_zh: ROSE：低开销双目事件-强度深度估计
authors: "Sankarshana Venugopal, Seokjun Moon, Mohammad Mostafavi, Jonghyun Choi"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=IjLumaGZ4h"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 轻量实时双目深度估计框架
tldr: 事件相机双目深度估计适合实时视觉任务，但现有稠密网络计算开销高、难以随数据复杂度扩展。ROSE提出低开销的实时框架，结合轻量事件表征网络并优化双目匹配流程，在保持精度的同时减小模型规模和计算量。该工作使用事件与强度图像实现高效深度估计，为低延迟双目感知提供了更实用的技术路线，并缓解了实时性与精度之间的矛盾。
source: ICLR-2025-Public
selection_source: conference_retrieval
motivation: 事件相机双目深度估计具备低延迟和高帧率优势，但现有方法计算开销大，难以满足实时应用。
method: ROSE结合轻量事件表征网络并优化双目匹配过程，在保证精度的同时降低模型规模与计算负载。
result: 该框架利用事件和强度图像实现低开销实时深度估计，缓解稠密网络随数据复杂度增长而难以扩展的问题。
conclusion: 为事件相机双目实时深度估计提供了更轻量高效的方案，推动其在实时视觉任务中的应用。
---

## Abstract
Stereo depth estimation using event cameras is a promising approach for real-time vision tasks, offering low-latency, high-speed data capture. However, existing methods often suffer from high computational overhead, limiting their real-time applicability. To address these challenges, we introduce ROSE (Reduced Overhead Stereo Event and Intensity) a Real-Time framework for efficient depth estimation from events and intensity images. Current approaches rely on dense networks that fail to scale with increasing data complexity, constraining both accuracy and speed. In contrast, ROSE incorporates lightweight event representation networks and optimizes the stereo matching process to reduce model size and computational load without compromising accuracy.
We replace conventional network components with efficient spatio-temporal representations and streamline adaptive aggregation modules, reducing computational complexity by 1000× compared to previous methods. Furthermore, we adapt event grouping strategies to better align with intensity images, improving the quality of depth estimation under various lighting and motion conditions. Extensive experiments on the DSEC and MVSEC benchmarks demonstrate that ROSE achieves real-time performance, boosting frame rates to 32.2 FPS on DSEC and 66.9 FPS on MVSEC while maintaining competitive depth accuracy. This marks a significant improvement over prior work in terms of speed and scalability, making ROSE a viable solution for real-time stereo depth estimation in resource-constrained environments. Our code and models will be released to support further advancements in the field.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
轻量实时双目深度估计框架。

### 2. 核心内容
事件相机双目深度估计适合实时视觉任务，但现有稠密网络计算开销高、难以随数据复杂度扩展。ROSE提出低开销的实时框架，结合轻量事件表征网络并优化双目匹配流程，在保持精度的同时减小模型规模和计算量。该工作使用事件与强度图像实现高效深度估计，为低延迟双目感知提供了更实用的技术路线，并缓解了实时性与精度之间的矛盾。

### 3. 对应检索需求
lightweight stereo matching for real time depth estimation on mobile devices。

### 4. 来源与原文
- Source：ICLR-2025-Public
- OpenReview：[https://openreview.net/forum?id=IjLumaGZ4h](https://openreview.net/forum?id=IjLumaGZ4h)
