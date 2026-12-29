---
title: "Hyden: A Hybrid Dual-Path Encoder for Monocular Geometry of High-resolution Images"
title_zh: Hyden：面向高分辨率图像单目几何的混合双路径编码器
authors: "Zaiwei Zhang, Marc Mapeke, Wei Ye, Rakesh Ranjan, JQ Huang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=2eL6yXLCh8"
tags: ["query:mono-depth"]
score: 9.0
evidence: 采用高效双路径编码器进行高分辨率单目深度、点图和法线估计
tldr: 高分辨率单目几何估计需要同时兼顾全局上下文与细节，但现有模型在多百万像素输入上的推理成本较高。本文提出混合双路径编码器 Hyden，用低分辨率视觉变换器分支获取全局信息，用全分辨率卷积网络分支保留细节，并通过轻量多层感知机融合特征。为缓解高分辨率监督不足，作者还引入自蒸馏框架生成伪标签。实验表明，该方法在深度、点图和表面法线估计上以更低推理成本取得更高精度。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 高分辨率单目几何估计需同时保留全局上下文与细节，但现有模型在多百万像素输入上推理成本较高。
method: 提出混合双路径编码器，将低分辨率视觉变换器与全分辨率卷积网络结合，并用自蒸馏补充高分辨率监督。
result: 该方法在深度、点图和表面法线估计上超过现有精度，同时显著降低高分辨率输入的推理成本。
conclusion: Hyden 说明双路径编码与自蒸馏可在高分辨率单目几何任务中兼顾精度和效率。
---

## Abstract
We present a hybrid dual-path vision encoder (Hyden) for high-resolution monocular depth, point map and surface normal estimation, surpassing state-of-the-art accuracy with a fraction of the inference cost. The architecture pairs a low-resolution Vision Transformer branch for global context with a full-resolution CNN branch for fine details, fusing features via a lightweight MLP before decoding. By exploiting the linear scaling of CNNs and constraining transformer computation to a fixed resolution, the model delivers fast inference even on multi-megapixel inputs. To overcome the scarcity of high-quality high-resolution supervision, we introduce a self-distillation framework that generates pseudo-labels from existing models at both lower resolution full images and high-resolution crops—global labels preserve geometric accuracy, while local labels capture sharper details. To demonstrate the flexibility of our approach, we integrate Hyden and our self-distillation method into DepthAnything-v2 for depth estimation and MoGe2 for surface normal and metric point map prediction, achieving state-of-the-art results on high-resolution benchmarks with the lowest inference latency among competing methods.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
采用高效双路径编码器进行高分辨率单目深度、点图和法线估计。

### 2. 核心内容
高分辨率单目几何估计需要同时兼顾全局上下文与细节，但现有模型在多百万像素输入上的推理成本较高。本文提出混合双路径编码器 Hyden，用低分辨率视觉变换器分支获取全局信息，用全分辨率卷积网络分支保留细节，并通过轻量多层感知机融合特征。为缓解高分辨率监督不足，作者还引入自蒸馏框架生成伪标签。实验表明，该方法在深度、点图和表面法线估计上以更低推理成本取得更高精度。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=2eL6yXLCh8](https://openreview.net/forum?id=2eL6yXLCh8)
