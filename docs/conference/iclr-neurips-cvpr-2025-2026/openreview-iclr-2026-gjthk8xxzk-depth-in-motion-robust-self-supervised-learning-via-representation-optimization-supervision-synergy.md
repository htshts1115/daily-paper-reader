---
title: "Depth in Motion: Robust Self-Supervised Learning via Representation-Optimization-Supervision Synergy"
title_zh: 运动中的深度：通过表示优化监督协同的鲁棒自监督学习
authors: "Huihui Yue, Xiangjun Yin, Yi Zhang, Kang Hao Cheong"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=gjtHK8xXZK"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 通过对应验证处理遮挡与弱纹理区域可迁移至鲁棒双目匹配
tldr: 针对自监督单目视频深度估计依赖光度不变假设、在动态场景中易受运动与遮挡破坏对应关系并偏向弱纹理区域的问题论文提出表示优化监督协同网络ROSS-Net其时空极线校准器从外观特征和时间维度验证对应关系并重构整体估计流程以联合缓解相互关联的失效模式实验表明该方法能提升动态场景下的鲁棒性并改善重尾残差监督问题为无标签视频几何感知提供了整体防御思路。
source: ICLR-2026-Rejected-Public
selection_source: conference_retrieval
motivation: 自监督单目视频深度融合依赖光度不变假设而运动和遮挡会破坏对应关系并导致弱纹理偏置。
method: 提出ROSS-Net协同网络及时空极线校准器STEC从外观特征和时间维度验证对应关系并重构优化监督流程。
result: 该方法联合缓解运动遮挡和重尾残差等失效模式提升了动态场景下自监督深度学习鲁棒性。
conclusion: 为无标签动态视频中的鲁棒几何感知提供了表示优化与监督协同的整体防御思路。
---

## Abstract
Self-supervised monocular depth estimation recovers scene geometry from unlabeled monocular videos, yet its reliance on photometric constancy tends to cause failures in dynamic scenes: motion and occlusion corrupt correspondences, bias optimization toward texture-sparse regions, and drive residuals into heavy-tailed distributions that undermine supervision. To address these challenges, we propose a Representation–Optimization–Supervision Synergy Network (ROSS-Net), which establishes a holistic defense by restructuring the entire estimation flow to mitigate interlinked failure modes. At the representation level, the Spatio-Temporal Epipolar Calibrator (STEC) validates correspondences across appearance, feature, and temporal cues to filter motion-induced mismatches while preserving dynamic evidence. At the optimization level, the Entropy-Guided Spectral Integrator (EGSI) calibrates depth-axis spectra to counter low-frequency optimization bias while adding no inference-time overhead. At the supervision level, the Order-Statistic Consensus Operator (OSCO) trims and reweights outlier residuals, converting noisy reprojections into robust supervision. Experiments on KITTI and NYUv2 show that ROSS-Net significantly outperforms prior methods under motion and occlusion, and generalizes strongly to unseen domains such as Make3D and ScanNet.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过对应验证处理遮挡与弱纹理区域可迁移至鲁棒双目匹配。

### 2. 核心内容
针对自监督单目视频深度估计依赖光度不变假设、在动态场景中易受运动与遮挡破坏对应关系并偏向弱纹理区域的问题论文提出表示优化监督协同网络ROSS-Net其时空极线校准器从外观特征和时间维度验证对应关系并重构整体估计流程以联合缓解相互关联的失效模式实验表明该方法能提升动态场景下的鲁棒性并改善重尾残差监督问题为无标签视频几何感知提供了整体防御思路。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Rejected-Public
- OpenReview：[https://openreview.net/forum?id=gjtHK8xXZK](https://openreview.net/forum?id=gjtHK8xXZK)
