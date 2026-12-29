---
title: "GemDepth: Geometry-Embedded Features for 3D-Consistent Video Depth"
title_zh: GemDepth：面向三维一致视频深度的几何嵌入特征
authors: "Yuecheng Liu, Junda Cheng, Longliang Liu, Wenjing Liao, Hanrui Cheng, Yuzhou Wang, Xin Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/f00ca714de95ff825d0ea8bb5a9ebf8fb7255d81.pdf"
tags: ["query:mono-depth"]
score: 5.0
evidence: 视频深度估计将单目深度预测扩展到时序域，强调几何一致性与细部保真
tldr: 现有视频深度方法依赖 Transformer 做时序平滑，在细部区域易出现空间模糊，且在旋转或大幅视角变化下难以保持严格三维几何一致。GemDepth 提出几何嵌入模块，通过预测帧间相机位姿生成隐式几何嵌入并注入深度网络，使模型显式感知相机运动与全局三维结构。该框架旨在缓解时序不一致问题并提升几何一致性，为将单目深度预测扩展到视频场景提供几何约束思路。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 现有视频深度方法依赖时序平滑，难以在旋转或大幅视角变化下维持严格的三维几何一致性。
method: 提出几何嵌入模块，预测帧间相机位姿并生成隐式几何嵌入注入深度网络，以增强相机运动与全局结构感知。
result: 摘要表明该框架针对细部空间模糊与时序不一致问题，目标是提升旋转和视角剧变场景下的三维一致性。
conclusion: 将显式相机运动与全局几何结构感知引入视频深度估计，可为单目深度预测的时序扩展提供几何约束。
---

## Abstract
Video depth estimation extends monocular prediction into the temporal domain to ensure coherence. However, existing methods often suffer from spatial blurring in fine-detail regions and temporal inconsistencies. We argue that current approaches, which primarily rely on temporal smoothing via Transformers, struggle to maintain strict 3D geometric consistency—particularly under rotations or drastic view changes. To address this, we propose GemDepth, a framework built on the insight that an explicit awareness of camera motion and global 3D structure is a prerequisite for 3D consistency. Distinctively, GemDepth introduces a Geometry-Embedding Module (GEM) that predicts inter-frame camera poses to generate implicit geometric embeddings. This injection of motion priors equips the network with intrinsic 3D perception and alignment capabilities. Guided by these geometric cues, our Alternating Spatio-Temporal Transformer (ASTT) captures latent point-level correspondences to simultaneously enhance spatial precision for sharp details and enforce rigorous temporal consistency. Furthermore, GemDepth employs a data-efficient training strategy, effectively bridging the gap between high efficiency and robust geometric consistency. As shown in Fig.2, comprehensive evaluations demonstrate that GemDepth achieves state-of-the-art performance across multiple datasets, particularly in complex dynamic scenarios.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
视频深度估计将单目深度预测扩展到时序域，强调几何一致性与细部保真。

### 2. 核心内容
现有视频深度方法依赖 Transformer 做时序平滑，在细部区域易出现空间模糊，且在旋转或大幅视角变化下难以保持严格三维几何一致。GemDepth 提出几何嵌入模块，通过预测帧间相机位姿生成隐式几何嵌入并注入深度网络，使模型显式感知相机运动与全局三维结构。该框架旨在缓解时序不一致问题并提升几何一致性，为将单目深度预测扩展到视频场景提供几何约束思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=A5KwfEqWSu](https://openreview.net/forum?id=A5KwfEqWSu)
