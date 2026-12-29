---
title: "Focal Split: Untethered Snapshot Depth from Differential Defocus"
title_zh: Focal Split：基于差分离焦的无缆快照深度感知
authors: "Luo, Junjie, Mamish, John, Fu, Alan, Concannon, Thomas, Hester, Josiah, Alexander, Emma, Guo, Qi"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Luo_Focal_Split_Untethered_Snapshot_Depth_from_Differential_Defocus_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 手持设备低算力实时深度，但基于离焦而非立体匹配
tldr: 针对便携设备上深度感知依赖主动光源或高算力的问题，Focal Split 提出一种无缆手持快照深度相机，利用消色差光学系统同时获取两幅差分离焦图像，并以每像素仅约500次浮点运算的差分离焦理论计算深度和置信度。原型接入树莓派5实现实时处理，验证了被动、低功耗片上深度感知的可行性，但其核心是离焦深度而非双摄立体匹配，与手机小基线双目主题仅有间接关联。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 面向便携设备被动、低功耗、片上实时深度感知需求，现有主动光源或高算力方案受限。
method: 利用消色差光学系统一次快照采集两幅差分失焦图像，并基于差分失焦理论逐像素计算深度与置信度。
result: 原型连接树莓派5实现实时处理，每像素仅需约500次浮点运算，展示无缆手持深度相机的可行性。
conclusion: 表明差分失焦可在低算力手持设备上实现被动快照深度感知，但并非双目立体匹配方案。
---

## Abstract
We introduce Focal Split, a handheld, snapshot depth camera with fully onboard power and computing based on depth-from-differential-defocus (DfDD). Focal Split is passive, avoiding power consumption of light sources. Its achromatic optical system simultaneously forms two differentially defocused images of the scene, which can be independently captured using two photosensors in a snapshot. The data processing is based on the DfDD theory, which efficiently computes a depth and a confidence value for each pixel with only 500 floating point operations (FLOPs) per pixel from the camera measurements. We demonstrate a Focal Split prototype, which comprises a handheld custom camera system connected to a Raspberry Pi 5 for real-time data processing. The system consumes 4.9 W and is powered on a 5 V, 10,000 mAh battery. The prototype can measure objects with distances from 0.4 m to 1.2 m, outputting 480 x 360 sparse depth maps at 2.1 frames per second (FPS) using unoptimized Python scripts. Focal Split is DIY friendly. A comprehensive guide to building your own Focal Split depth camera, code, and additional data can be found at https://focal-split.qiguo.org.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
手持设备低算力实时深度，但基于离焦而非立体匹配。

### 2. 核心内容
针对便携设备上深度感知依赖主动光源或高算力的问题，Focal Split 提出一种无缆手持快照深度相机，利用消色差光学系统同时获取两幅差分离焦图像，并以每像素仅约500次浮点运算的差分离焦理论计算深度和置信度。原型接入树莓派5实现实时处理，验证了被动、低功耗片上深度感知的可行性，但其核心是离焦深度而非双摄立体匹配，与手机小基线双目主题仅有间接关联。

### 3. 对应检索需求
lightweight stereo matching for real time depth estimation on mobile devices。

### 4. 来源与原文
- Source：CVPR-2025-Accepted
- OpenReview：[https://openaccess.thecvf.com/content/CVPR2025/html/Luo_Focal_Split_Untethered_Snapshot_Depth_from_Differential_Defocus_CVPR_2025_paper.html](https://openaccess.thecvf.com/content/CVPR2025/html/Luo_Focal_Split_Untethered_Snapshot_Depth_from_Differential_Defocus_CVPR_2025_paper.html)
