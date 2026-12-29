---
title: Revisiting Emergent Correspondence from Transformers for Self-supervised Multi-frame Depth Estimation
title_zh: 重新审视Transformer涌现对应关系用于自监督多帧深度估计
authors: "Honggyu An, Jin Hyeon Kim, Seonghoon Park, Jaewoo Jung, Jisang Han, Seungryong Kim"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=xAZLCWbsTF"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 无位姿多帧深度估计与交叉注意力代价体
tldr: 针对传统基于极线几何的代价体假设静态环境且推理时需要位姿、在动态物体和噪声场景中易失效的问题，论文重新审视Transformer中的交叉注意力图，将其作为完整代价体用于自监督多帧深度估计。该方法无需显式位姿信息即可整合多帧几何线索，并缓解动态场景假设限制。其贡献在于为多帧深度估计提供更鲁棒的对应关系建模思路，可迁移至无位姿或非严格标定的深度估计场景。
source: ICLR-2025-Public
selection_source: conference_retrieval
motivation: 传统极线代价体假设静态环境且推理需要位姿，在动态物体和噪声场景中易失效。
method: 将Transformer交叉注意力图作为完整代价体，用于自监督多帧深度估计并避免显式位姿。
result: 无需位姿信息即可整合多帧几何线索，并缓解静态环境假设限制。
conclusion: 为多帧深度估计提供更鲁棒的对应关系建模思路，可迁移至无位姿或非严格标定场景。
---

## Abstract
Self-supervised multi-frame depth estimation predicts depth by leveraging geometric cues from multiple input frames. Traditional methods construct cost volumes based on epipolar geometry to explicitly integrate the geometric information from these input frames. Although this approach may seem effective, the epipolar-based cost volume has two key limitations: (1) it assumes a static environment, and (2) requires pose information during inference. As a result, this cost volume fails in real-world scenarios where dynamic objects and image noise are often present, and pose information is unavailable. In this paper, we demonstrate that the cross-attention map can function as a full cost volume to address these limitations. Specifically, we find that training the cross-attention layers for image reconstruction enables them to implicitly learn a warping function within the cross-attention, resembling the explicit epipolar warping used in traditional self-supervised depth estimation methods. To this end, we propose the CRoss-Attention map and Feature aggregaTor (CRAFT), which is designed to effectively leverage the matching information of the cross-attention map by aggregating and refining the full cost volume. Additionally, we utilize CRAFT in a hierarchical manner to progressively improve depth prediction results through a coarse-to-fine approach. Thorough evaluations on the KITTI and Cityscapes datasets demonstrate that our approach outperforms traditional methods. In contrast to previous methods that employ epipolar-based cost volumes, which often struggle in regions with dynamic objects and image noise, our method demonstrates robust performance and provides accurate depth predictions in these challenging conditions.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
无位姿多帧深度估计与交叉注意力代价体。

### 2. 核心内容
针对传统基于极线几何的代价体假设静态环境且推理时需要位姿、在动态物体和噪声场景中易失效的问题，论文重新审视Transformer中的交叉注意力图，将其作为完整代价体用于自监督多帧深度估计。该方法无需显式位姿信息即可整合多帧几何线索，并缓解动态场景假设限制。其贡献在于为多帧深度估计提供更鲁棒的对应关系建模思路，可迁移至无位姿或非严格标定的深度估计场景。

### 3. 对应检索需求
uncalibrated stereo depth estimation dual camera。

### 4. 来源与原文
- Source：ICLR-2025-Public
- OpenReview：[https://openreview.net/forum?id=xAZLCWbsTF](https://openreview.net/forum?id=xAZLCWbsTF)
