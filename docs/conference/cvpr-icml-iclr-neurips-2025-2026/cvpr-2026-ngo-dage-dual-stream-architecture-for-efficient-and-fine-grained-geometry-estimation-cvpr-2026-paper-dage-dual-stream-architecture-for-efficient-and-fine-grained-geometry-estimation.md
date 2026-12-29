---
title: "DAGE: Dual-Stream Architecture for Efficient and Fine-Grained Geometry Estimation"
title_zh: DAGE：用于高效细粒度几何估计的双流架构
authors: "Ngo, Tuan Duc, Huang, Jiahui, Oh, Seoung Wug, Blackburn-Matzen, Kevin, Kalogerakis, Evangelos, Gan, Chuang, Lee, Joon-Young"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Ngo_DAGE_Dual-Stream_Architecture_for_Efficient_and_Fine-Grained_Geometry_Estimation_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 非标定多视图几何与位姿估计的双流Transformer
tldr: 针对非标定多视图或视频输入下高分辨率、长序列几何与相机位姿估计困难的问题，论文提出DAGE双流Transformer架构。该方法将全局一致性与细节解耦：低分辨率流构建视图一致表示并估计相机，高分辨率流保留边界和小结构，再通过轻量适配器融合。该设计旨在高效获得细粒度几何估计，为无标定多视图几何处理提供可迁移思路，但不直接进行双目深度匹配。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 非标定多视图或视频输入下，高分辨率和长序列的几何与相机位姿估计仍具挑战。
method: 采用双流Transformer解耦全局一致性与细节，低分辨率流估计相机，高分辨率流保留边界，并用轻量适配器融合。
result: 实现高效且细粒度的几何与相机位姿估计，兼顾全局一致性和局部结构。
conclusion: 为无标定多视图几何处理提供可迁移思路，但不直接进行双目深度匹配。
---

## Abstract
Estimating accurate, view-consistent geometry and camera poses from uncalibrated multi-view/video inputs remains challenging--especially at high spatial resolutions and over long sequences. We present DAGE, a dual-stream transformer whose main novelty is to disentangle global coherence from fine detail. A low-resolution stream operates on aggressively downsampled frames with alternating frame/global attention to build a view-consistent representation and estimate cameras efficiently, while a high-resolution stream processes the original images per-frame to preserve sharp boundaries and small structures. A lightweight adapter fuses these streams via cross-attention, injecting global context without disturbing the pretrained single-frame pathway. This design scales resolution and clip length independently, supports inputs up to 2K, and maintains practical inference cost. DAGE delivers sharp depth/pointmaps, strong cross-view consistency, and accurate poses, establishing new state-of-the-art results for video geometry estimation and multi-view reconstruction.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
非标定多视图几何与位姿估计的双流Transformer。

### 2. 核心内容
针对非标定多视图或视频输入下高分辨率、长序列几何与相机位姿估计困难的问题，论文提出DAGE双流Transformer架构。该方法将全局一致性与细节解耦：低分辨率流构建视图一致表示并估计相机，高分辨率流保留边界和小结构，再通过轻量适配器融合。该设计旨在高效获得细粒度几何估计，为无标定多视图几何处理提供可迁移思路，但不直接进行双目深度匹配。

### 3. 对应检索需求
uncalibrated stereo depth estimation dual camera。

### 4. 来源与原文
- Source：CVPR-2026-Accepted
- OpenReview：[https://openaccess.thecvf.com/content/CVPR2026/html/Ngo_DAGE_Dual-Stream_Architecture_for_Efficient_and_Fine-Grained_Geometry_Estimation_CVPR_2026_paper.html](https://openaccess.thecvf.com/content/CVPR2026/html/Ngo_DAGE_Dual-Stream_Architecture_for_Efficient_and_Fine-Grained_Geometry_Estimation_CVPR_2026_paper.html)
