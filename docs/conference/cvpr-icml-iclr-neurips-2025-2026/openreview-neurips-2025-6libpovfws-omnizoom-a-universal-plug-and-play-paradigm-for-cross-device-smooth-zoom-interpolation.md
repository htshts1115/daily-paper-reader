---
title: "OmniZoom: A Universal Plug-and-Play Paradigm for Cross-Device Smooth Zoom Interpolation"
title_zh: OmniZoom：跨设备平滑变焦插值的通用即插即用范式
authors: "Xiaoan Zhu, Yue Zhao, Tianyang Hu, Jiaming Guo, Yulan Zeng, Renjing Pei, Fenglong Song, Huajun Feng"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=6LIbPoVFWS"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 双摄手机变焦过程中的几何与光度不一致问题
tldr: 针对双摄手机在变焦切换时因内外参差异和图像处理管线不同而产生几何与光度不一致的问题，论文提出通用即插即用范式OmniZoom。该方法利用3D高斯泼溅生成跨设备虚拟数据，通过空间过渡建模解耦几何特征，以缓解真实配对数据稀缺和动态场景运动歧义。该工作为双摄手机跨设备平滑变焦插值提供数据生成与一致性建模方案，对双摄几何校正问题具有方法借鉴意义。
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: 双摄手机变焦切换时内外参差异和图像处理管线不同会造成几何与光度不一致。
method: 提出OmniZoom即插即用范式，利用3D高斯泼溅生成跨设备虚拟数据并建模空间过渡。
result: 缓解了跨设备配对数据稀缺和动态运动歧义，支持双摄手机平滑变焦插值。
conclusion: 为双摄手机跨设备图像一致性和变焦过渡提供通用解决方案。
---

## Abstract
Dual-camera smartphones suffer from geometric and photometric inconsistencies during zoom transitions, primarily due to disparities in intrinsic/extrinsic parameters and divergent image processing pipelines between the two cameras. Existing interpolation methods struggle to effectively address this issue, constrained by the lack of ground-truth datasets and motion ambiguity in dynamic scenarios.
To overcome these challenges, we propose OmniZoom, a universal plug-and-play paradigm for cross-device smooth zoom interpolation. 
Specifically, we present a novel cross-device virtual data generation method utilizing 3D Gaussian Splatting. This method tackles data scarcity by decoupling geometric features via spatial transition modeling and correcting photometric variations with dynamic color adaptation. It is further enhanced by cross-domain consistency learning for device-agnostic semantic alignment. Additionally, we introduce a plug-and-play 3D-TPR (3D Trajectory Progress Ratio Mapping) framework that surmounts 2D spatial limitations. As components of our framework, a texture-focus strategy is introduced for high-frequency detail preservation, incorporating mask penalty constraints to suppress interpolation artifacts. Our pipeline exhibits broad compatibility with diverse interpolation methods and achieves good performance across multiple public benchmarks. Real-world evaluations on various smartphone platforms also reveal significant quality improvements after fine-tuning on our synthetic data, which underscores the robustness and practical effectiveness of our approach for cross-device zoom applications.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
双摄手机变焦过程中的几何与光度不一致问题。

### 2. 核心内容
针对双摄手机在变焦切换时因内外参差异和图像处理管线不同而产生几何与光度不一致的问题，论文提出通用即插即用范式OmniZoom。该方法利用3D高斯泼溅生成跨设备虚拟数据，通过空间过渡建模解耦几何特征，以缓解真实配对数据稀缺和动态场景运动歧义。该工作为双摄手机跨设备平滑变焦插值提供数据生成与一致性建模方案，对双摄几何校正问题具有方法借鉴意义。

### 3. 对应检索需求
mobile stereo depth estimation smartphone dual camera。

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=6LIbPoVFWS](https://openreview.net/forum?id=6LIbPoVFWS)
