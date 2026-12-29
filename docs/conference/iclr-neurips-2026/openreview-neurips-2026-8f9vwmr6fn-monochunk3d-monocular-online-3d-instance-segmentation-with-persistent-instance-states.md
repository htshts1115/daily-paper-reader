---
title: "MonoChunk3D: Monocular Online 3D Instance Segmentation with Persistent Instance States"
title_zh: MonoChunk3D：带持久实例状态的单目在线三维实例分割
authors: "Yibo Zhao, Jingzhi Zhou, Yigong Zhang, Jian Yang, Jin Xie"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=8F9VWmr6fN"
tags: ["query:mono-depth"]
score: 4.0
evidence: 利用基础模型从单目RGB重建几何，与单目深度相关但目标是三维实例分割
tldr: 单目在线三维实例分割要求智能体仅凭RGB流持续构建物体级三维理解，但缺少深度与相机位姿使几何重建困难且噪声较大。MonoChunk3D利用重建基础模型从单目图像恢复几何与跨视角线索，并引入持久实例状态以缓解部分观测带来的不稳定问题。实验表明该方法能在流式观测下保持更稳定的实例表示和更时间一致的在线分割结果，推动单目具身感知应用发展。该方法为无深度输入下的物体级三维理解提供了可行方案。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 单目RGB流缺少深度和相机位姿，重建几何噪声大且不完整，导致在线三维实例分割不稳定。
method: 提出MonoChunk3D，利用重建基础模型恢复单目几何与跨视角线索，并维护持久实例状态进行在线分割。
result: 该方法在流式单目观测下获得更稳定的实例表示和更时间一致的三维实例分割结果。
conclusion: 为具身智能体在无深度输入下构建物体级三维理解提供了可行方案。
---

## Abstract
Monocular online 3D instance segmentation enables embodied agents to build object-level 3D understanding while continuously exploring their environments. Unlike RGB-D settings, monocular RGB streams lack direct depth and camera pose information, making geometry reconstruction necessary for 3D segmentation. Recent reconstruction foundation models (RFMs) have made this task more feasible by recovering 3D geometry and cross-view cues from monocular images. However, reconstructed geometry remains noisy and incomplete, and streaming observations provide only partial views of object instances, making local observations insufficient for stable instance representations and temporally consistent segmentation. We propose MonoChunk3D, an online 3D instance segmentation framework that incrementally reconstructs, aligns, and segments incoming monocular RGB chunks. Rather than treating reconstructed geometry merely as input, the framework adaptively integrates complementary RFM-derived cross-view priors with 3D geometric features to initialize current-chunk instance queries. To overcome the limitations of local observations, we maintain compact persistent instance states composed of explicit prototypes, implicit query embeddings, and spatial bounds to preserve long-term instance context. These states are propagated as history-aware queries and jointly decoded with current-chunk queries, allowing the preserved instance context to directly guide current-chunk segmentation. The resulting predictions are associated with historical instances to update the persistent states, enabling temporally consistent segmentation over streaming observations. Experiments on ScanNet200, ScanNetV2, and SceneNN show that MonoChunk3D achieves consistent improvements over existing methods in the monocular online setting.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用基础模型从单目RGB重建几何，与单目深度相关但目标是三维实例分割。

### 2. 核心内容
单目在线三维实例分割要求智能体仅凭RGB流持续构建物体级三维理解，但缺少深度与相机位姿使几何重建困难且噪声较大。MonoChunk3D利用重建基础模型从单目图像恢复几何与跨视角线索，并引入持久实例状态以缓解部分观测带来的不稳定问题。实验表明该方法能在流式观测下保持更稳定的实例表示和更时间一致的在线分割结果，推动单目具身感知应用发展。该方法为无深度输入下的物体级三维理解提供了可行方案。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=8F9VWmr6fN](https://openreview.net/forum?id=8F9VWmr6fN)
