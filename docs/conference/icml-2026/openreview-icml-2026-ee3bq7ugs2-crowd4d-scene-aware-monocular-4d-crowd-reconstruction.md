---
title: "Crowd4D: Scene-Aware Monocular 4D Crowd Reconstruction"
title_zh: Crowd4D：场景感知的单目4D人群重建
authors: "Hongbo Kang, Tianyi Zhou, Qingyang Yang, Hongwei Wen, Jing Huang, Yu-Kun Lai, Kun Li"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/c4493602d79a801239f82affe69e6d8813c91e78.pdf"
tags: ["query:mono-depth"]
score: 4.0
evidence: 单目视频重建中的度量尺度与深度歧义
tldr: 针对单目视频大规模场景人群4D重建中深度歧义与单平面假设导致的尺度不可靠问题，提出场景感知的联合优化框架，显式引入场景几何并通过多阶段优化保证图像与场景空间一致。方法重点解决人与场景在尺度和位置上的对齐瓶颈。实验表明可在大规模场景中获得更一致的度量尺度与空间布局，为单目人群运动重建提供新思路。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 单目人群重建受深度歧义与单平面假设影响，度量尺度不可靠且复杂地形下易漂移。
method: 提出场景感知的4D人群重建框架，显式引入场景几何并用多阶段优化联合优化人群与场景。
result: 在大规模场景中改善了人与场景的尺度与位置对齐，缓解空间漂移。
conclusion: 为单目视频下场景一致的人群运动重建提供了新框架。
---

## Abstract
Recovering scene-consistent 4D crowd motion from monocular video in large-scale scenes remains challenging due to severe depth ambiguity and complex scene geometry. Existing monocular crowd reconstruction methods typically rely on single-plane assumptions, leading to unreliable metric scale and spatial drift under complex terrain. We propose Crowd4D, the first scene-aware 4D crowd reconstruction framework that jointly optimizes the crowd and scene from a monocular RGB video in large-scale scenes. Crowd4D explicitly incorporates scene geometry and ensures consistency across image and scene spaces via a multi-stage optimization strategy. A key bottleneck of this task lies in accurate human–scene alignment, particularly in scale and position. However, human and scene reconstructions are typically decoupled. To address this, we introduce the Human–Scene Interaction Proxy (HSIP) as an intermediate representation, derived from Scene Interaction Point Clouds and a Scene Interaction Surface (SIPC\&SIS), which encode explicit scene-aware geometric priors and redefine the optimization space for large-scale monocular 4D crowd reconstruction. To further improve temporal stability under occlusions, we introduce Crowd Structural Coherence Regularization (CSCR), which leverages HSIP-based spatial priors to impose soft temporal consistency on pairwise relative displacements and directions within local crowd neighborhoods. Extensive experiments demonstrate that Crowd4D consistently outperforms existing state-of-the-art methods and enables robust monocular 4D crowd reconstruction in complex, large-scale real-world scenes. Project page is available at https://cic.tju.edu.cn/faculty/likun/projects/Crowd4D.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
单目视频重建中的度量尺度与深度歧义。

### 2. 核心内容
针对单目视频大规模场景人群4D重建中深度歧义与单平面假设导致的尺度不可靠问题，提出场景感知的联合优化框架，显式引入场景几何并通过多阶段优化保证图像与场景空间一致。方法重点解决人与场景在尺度和位置上的对齐瓶颈。实验表明可在大规模场景中获得更一致的度量尺度与空间布局，为单目人群运动重建提供新思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=Ee3bQ7uGs2](https://openreview.net/forum?id=Ee3bQ7uGs2)
