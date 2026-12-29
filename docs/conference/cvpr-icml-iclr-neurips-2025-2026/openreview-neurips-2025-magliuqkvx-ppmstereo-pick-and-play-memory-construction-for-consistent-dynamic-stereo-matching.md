---
title: "PPMStereo: Pick-and-Play Memory Construction for Consistent Dynamic Stereo Matching"
title_zh: PPMStereo：面向一致动态立体匹配的即插即用记忆构建
authors: "Yun Wang, Junjie Hu, Qiaole Dong, Yongjian Zhang, Yanwei Fu, Tin Lun Lam, Dapeng Wu"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=MaglIUQKVX"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 动态立体匹配与时序一致的深度估计
tldr: 针对动态立体视频中长程时序一致性建模与计算效率难以兼顾的问题，本文提出PPMStereo框架，构建即插即用的记忆缓冲器存储并检索长程时空信息，在保持高效计算的同时实现时序一致的动态立体匹配与深度估计。实验表明该方法在动态场景下的时序一致性与精度优于现有方案，为增强现实等实时双目深度应用提供更稳定的结果。
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: 动态立体视频中长程时序一致性建模与计算效率存在根本权衡，现有方法难以兼顾两者。
method: 提出即插即用的记忆缓冲器，以高效方式存储和检索长程时空信息来约束动态立体匹配的时序一致性。
result: 在动态立体场景中取得更优的时序一致性与深度精度，同时保持较低计算开销。
conclusion: 为增强现实等实时双目视频深度应用提供了更稳定高效的解决方案。
---

## Abstract
Temporally consistent depth estimation from stereo video is critical for real-world applications such as augmented reality, where inconsistent depth estimation disrupts the immersion of users.
Despite its importance, this task remains challenging due to the difficulty in modeling long-term temporal consistency in a computationally efficient manner.
Previous methods attempt to address this by aggregating spatio-temporal information but face a fundamental trade-off: limited temporal modeling provides only modest gains, whereas capturing long-range dependencies significantly increases computational cost.
To address this limitation, we introduce a memory buffer for modeling long-range spatio-temporal consistency while achieving efficient dynamic stereo matching.
Inspired by the two-stage decision-making process in humans, we propose a Pick-and-Play Memory (PPM) construction module for dynamic Stereo matching, dubbed as PPMStereo. PPM consists of a pick process that identifies the most relevant frames and a play process that weights the selected frames adaptively for spatio-temporal aggregation.
This two-stage collaborative process maintains a compact yet highly informative memory buffer while achieving temporally consistent information aggregation.
Extensive experiments validate the effectiveness of PPMStereo, demonstrating state-of-the-art performance in both accuracy and temporal consistency.Codes are available at \textcolor{blue}{https://github.com/cocowy1/PPMStereo}.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
动态立体匹配与时序一致的深度估计。

### 2. 核心内容
针对动态立体视频中长程时序一致性建模与计算效率难以兼顾的问题，本文提出PPMStereo框架，构建即插即用的记忆缓冲器存储并检索长程时空信息，在保持高效计算的同时实现时序一致的动态立体匹配与深度估计。实验表明该方法在动态场景下的时序一致性与精度优于现有方案，为增强现实等实时双目深度应用提供更稳定的结果。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=MaglIUQKVX](https://openreview.net/forum?id=MaglIUQKVX)
