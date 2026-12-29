---
title: "Depth in Motion: Robust Self-Supervised Learning via Representation-Optimization-Supervision Synergy"
title_zh: 运动中的深度：通过表示-优化-监督协同实现鲁棒自监督学习
authors: "Huihui Yue, Xiangjun Yin, Yi Zhang, Kang Hao Cheong"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=gjtHK8xXZK"
tags: ["query:mono-depth"]
score: 9.0
evidence: 面向动态场景鲁棒性的自监督单目深度估计
tldr: 自监督单目深度估计依靠光度一致性从无标注视频恢复场景几何，但动态场景中的运动与遮挡会破坏对应关系，使优化偏向弱纹理区域并导致残差重尾，破坏监督信号。本文提出表示-优化-监督协同网络ROSS-Net，在表示层引入时空极线校准器以跨外观、特征与时间验证对应关系，并重构整体估计流程以协同应对相互关联的失败模式。研究旨在提升动态场景下自监督深度估计的鲁棒性，对移动端视频深度获取具有参考价值。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 自监督单目深度估计依赖光度不变假设，在动态场景中运动与遮挡破坏对应关系并导致重尾残差，削弱监督效果。
method: 提出ROSS-Net网络，设计时空极线校准器STEC跨外观、特征和时间验证对应关系，并协同重构表示、优化与监督流程。
result: 通过整体流程重组对动态场景下相互关联的失败模式形成系统防御，提升自监督深度估计在运动与遮挡条件下的稳健性。
conclusion: 该工作表明表示、优化与监督协同设计可有效缓解动态场景下自监督单目深度估计的退化问题。
---

## Abstract
Self-supervised monocular depth estimation recovers scene geometry from unlabeled monocular videos, yet its reliance on photometric constancy tends to cause failures in dynamic scenes: motion and occlusion corrupt correspondences, bias optimization toward texture-sparse regions, and drive residuals into heavy-tailed distributions that undermine supervision. To address these challenges, we propose a Representation–Optimization–Supervision Synergy Network (ROSS-Net), which establishes a holistic defense by restructuring the entire estimation flow to mitigate interlinked failure modes. At the representation level, the Spatio-Temporal Epipolar Calibrator (STEC) validates correspondences across appearance, feature, and temporal cues to filter motion-induced mismatches while preserving dynamic evidence. At the optimization level, the Entropy-Guided Spectral Integrator (EGSI) calibrates depth-axis spectra to counter low-frequency optimization bias while adding no inference-time overhead. At the supervision level, the Order-Statistic Consensus Operator (OSCO) trims and reweights outlier residuals, converting noisy reprojections into robust supervision. Experiments on KITTI and NYUv2 show that ROSS-Net significantly outperforms prior methods under motion and occlusion, and generalizes strongly to unseen domains such as Make3D and ScanNet.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向动态场景鲁棒性的自监督单目深度估计。

### 2. 核心内容
自监督单目深度估计依靠光度一致性从无标注视频恢复场景几何，但动态场景中的运动与遮挡会破坏对应关系，使优化偏向弱纹理区域并导致残差重尾，破坏监督信号。本文提出表示-优化-监督协同网络ROSS-Net，在表示层引入时空极线校准器以跨外观、特征与时间验证对应关系，并重构整体估计流程以协同应对相互关联的失败模式。研究旨在提升动态场景下自监督深度估计的鲁棒性，对移动端视频深度获取具有参考价值。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=gjtHK8xXZK](https://openreview.net/forum?id=gjtHK8xXZK)
