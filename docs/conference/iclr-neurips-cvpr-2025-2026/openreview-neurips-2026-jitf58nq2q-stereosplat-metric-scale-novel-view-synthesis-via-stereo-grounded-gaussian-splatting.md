---
title: "StereoSplat: Metric-Scale Novel View Synthesis via Stereo-Grounded Gaussian Splatting"
title_zh: StereoSplat：基于双目光照的高斯泼溅度量尺度新视角合成
authors: "Vladimir Yugay, Denis Rozumny, Theo Gevers, Elias Vansteenkiste, Martin R. Oswald, Diogo Luvizon"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=JitF58nQ2Q"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 采用原生双目架构从双视图提取视差以实现度量尺度合成
tldr: 现有新视角合成方法多为单目范式而忽视双目图像对的几何约束。本文提出StereoSplat前馈三维高斯泼溅架构：由基础双目骨干提取多尺度特征与视差经跨视角融合和门控空间细化解码为逐像素三维高斯并用可学习深度自适应聚合降低冗余最终实现可靠的度量尺度新视角合成体现原生双目架构的价值。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 单目新视角合成方法忽略了双图之间的几何关系导致尺度不可靠因此需要利用原生双目信息获得度量尺度的重建结果。
method: 构建前馈三维高斯泼溅架构从基础双目骨干提取多尺度特征和视差经跨视角融合门控细化生成逐像素三维高斯并用可学习深度自适应聚合减少重叠视图冗余。
result: 摘要称该方法能够实现可靠且具有度量尺度的新视角合成；具体定量结果未在给定摘要中给出。
conclusion: 将原生双目结构与三维高斯表示结合为立体视频提供了一种具备真实尺度的前馈式新视角合成方案。
---

## Abstract
We present StereoSplat, a feed-forward 3D Gaussian Splatting architecture designed explicitly for stereo videos to achieve reliable, metric-scale novel-view synthesis. Unlike monocular approaches that neglect the nature of binocular pairs, StereoSplat adopts a native stereo architecture that extracts dense multi-scale latent features and disparity from a foundation stereo backbone and feeds them into a dedicated Gaussian decoder. Our decoder utilizes cross-view feature fusion and gated spatial refinement to directly translate these rich representations into per-pixel 3D Gaussians. To resolve the high redundancy of per-pixel predictions across overlapping views, we propose a learnable depth-adaptive aggregation mechanism that clusters and aggregates primitives in inverse-depth space while preserving fine-grained details. To support robust training and generalization, we introduce XRStereo, a large-scale synthetic dataset of stereo video featuring various rig configurations tailored to match the physical hardware of real-world platforms. Trained exclusively on synthetic data and evaluated across challenging benchmarks, StereoSplat yields substantial improvements in the depth accuracy of rendered novel views over established baselines while maintaining high-fidelity novel view synthesis. By overcoming prior geometric limitations, our framework enables robust zero-shot transfer to real-world domains, offering a scalable geometric foundation for spatial computing in mixed reality, autonomous driving, and robotics.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
采用原生双目架构从双视图提取视差以实现度量尺度合成。

### 2. 核心内容
现有新视角合成方法多为单目范式而忽视双目图像对的几何约束。本文提出StereoSplat前馈三维高斯泼溅架构：由基础双目骨干提取多尺度特征与视差经跨视角融合和门控空间细化解码为逐像素三维高斯并用可学习深度自适应聚合降低冗余最终实现可靠的度量尺度新视角合成体现原生双目架构的价值。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=JitF58nQ2Q](https://openreview.net/forum?id=JitF58nQ2Q)
