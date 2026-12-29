---
title: "DERD-Net: Learning Depth from Event-based Ray Densities"
title_zh: DERD-Net：从基于事件的射线密度学习深度
authors: "Diego de Oliveira Hitzges, Suman Ghosh, Guillermo Gallego"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=0KnZasL9nA"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 基于视差空间图像的事件双目深度估计
tldr: 针对事件数据异步流式、传统图像式网络难以处理的问题，该工作将事件相机反投影到三维空间形成视差空间图像，以射线密度编码场景结构，并设计可扩展网络在单目和双目设置下逐像素估计深度。实验表明框架能适应不同事件相机配置并保持像素级深度估计能力，为事件视觉中的多视图立体深度估计与定位建图提供通用表征方法。
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: 针对事件数据异步流式、传统图像式网络难以处理的问题，研究事件相机在单目和双目中的逐像素深度估计。
method: 将事件反投影到三维空间形成视差空间图像，用射线密度编码场景结构，并设计可扩展网络从事件学习深度。
result: 在单目和双目事件配置下实现像素级深度估计，展示该框架对不同事件相机设置的适应性。
conclusion: 为事件视觉中的多视图立体深度估计与定位建图提供灵活可扩展的通用表征方法。
---

## Abstract
Event cameras offer a promising avenue for multi-view stereo depth estimation and Simultaneous Localization And Mapping (SLAM) due to their ability to detect blur-free 3D edges at high-speed and over broad illumination conditions. However, traditional deep learning frameworks designed for conventional cameras struggle with the asynchronous, stream-like nature of event data, as their architectures are optimized for discrete, image-like inputs. We propose a scalable, flexible and adaptable framework for pixel-wise depth estimation with event cameras in both monocular and stereo setups. The 3D scene structure is encoded into disparity space images (DSIs), representing spatial densities of rays obtained by back-projecting events into space via known camera poses. Our neural network processes local subregions of the DSIs combining 3D convolutions and a recurrent structure to recognize valuable patterns for depth prediction. Local processing enables fast inference with full parallelization and ensures constant ultra-low model complexity and memory costs, regardless of camera resolution. Experiments on standard benchmarks (MVSEC and DSEC datasets) demonstrate unprecedented effectiveness:
(i) using purely monocular data, our method achieves comparable results to existing stereo methods; (ii) when applied to stereo data, it strongly outperforms all state-of-the-art (SOTA) approaches, reducing the mean absolute error by at least 42\%; (iii) our method also allows for increases in depth completeness by more than 3-fold while still yielding a reduction in median absolute error of at least 30\%. Given its remarkable performance and effective processing of event-data, our framework holds strong potential to become a standard approach for using deep learning for event-based depth estimation and SLAM.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于视差空间图像的事件双目深度估计。

### 2. 核心内容
针对事件数据异步流式、传统图像式网络难以处理的问题，该工作将事件相机反投影到三维空间形成视差空间图像，以射线密度编码场景结构，并设计可扩展网络在单目和双目设置下逐像素估计深度。实验表明框架能适应不同事件相机配置并保持像素级深度估计能力，为事件视觉中的多视图立体深度估计与定位建图提供通用表征方法。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=0KnZasL9nA](https://openreview.net/forum?id=0KnZasL9nA)
