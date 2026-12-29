---
title: "VP-MonoMF: Visual Prompt Guided Monocular 3D Object Detection with Multiscale Fusion"
title_zh: VP-MonoMF：视觉提示引导的多尺度融合单目三维目标检测
authors: "Ye Yu, Wei Liu, Jun Yi, Lu Qiang, Jun Yu"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=z9DqVFI1QN"
tags: ["query:mono-depth"]
score: 4.0
evidence: 在单目三维目标检测中使用单图深度估计，而非深度图预测
tldr: 单目三维目标检测需从单张图像估计深度，但现有方法同时训练二维和三维分支会相互干扰，且忽视相机位姿变化并受小目标像素面积限制。本文提出视觉提示引导的多尺度融合方法VP-MonoMF，设计多深度融合模块并引入视觉提示以提升单目三维检测。该方法旨在改善小目标检测精度与相机位姿变化下的鲁棒性。该工作为单目三维目标检测提供新方案，但其输出目标是三维检测框而非稠密深度图。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目三维目标检测中二维三维分支相互干扰，相机位姿变化和小目标像素不足影响精度。
method: 提出VP-MonoMF，采用视觉提示引导和多尺度融合，设计多深度融合模块提升单目三维检测。
result: 实验上旨在提高小目标检测精度并缓解相机位姿变化带来的不利影响。
conclusion: 为单目三维目标检测提供视觉提示与多尺度融合方案，但不以稠密深度估计为目标。
---

## Abstract
Depth estimation from a single image remains a challenging task in monocular 3D object detection. Existing methods improve the detection accuracy by leveraging more precise 2D and 3D information. However, they simultaneously train 2D and 3D detection branches, which inevitably affect each other. Meanwhile, they often overlook the adverse effects caused by variations in camera pose. Furthermore, although they achieve satisfactory detection accuracy on large objects, their accuracy on small objects remains limited due to limited pixel areas. To address these issues, we propose a Visual Prompt Guided Monocular 3D Object Detection Method with Multiscale Fusion (VP-MonoMF). Specifically, we first develop a Multi-Depth Fusion (MDF) module as the 3D detection branch, which integrates multi-scale information from both global depth maps and local 3D depth information. Then, we train MDF in the first stage and the 2D Detector in the second stage to mitigate mutual interference. To minimize the impact of the camera pose variance, MDF utilizes a 3D Depth Reconstruction (3DR) module to correct depth map deviations. Furthermore, we introduce a Visual Prompt Fusion (VPF) module to enhance small object features by adaptively adjusting weights based on object size. We conduct experiments on the KITTI dataset. VP-MonoMF achieves state-of-the-art performance in monocular 3D object detection task. The code will be
made available upon acceptance of the paper.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
在单目三维目标检测中使用单图深度估计，而非深度图预测。

### 2. 核心内容
单目三维目标检测需从单张图像估计深度，但现有方法同时训练二维和三维分支会相互干扰，且忽视相机位姿变化并受小目标像素面积限制。本文提出视觉提示引导的多尺度融合方法VP-MonoMF，设计多深度融合模块并引入视觉提示以提升单目三维检测。该方法旨在改善小目标检测精度与相机位姿变化下的鲁棒性。该工作为单目三维目标检测提供新方案，但其输出目标是三维检测框而非稠密深度图。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=z9DqVFI1QN](https://openreview.net/forum?id=z9DqVFI1QN)
