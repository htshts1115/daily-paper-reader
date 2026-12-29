---
title: "PRISM: Learning Realistic Depth via Physics-Grounded Noise Disentanglement with Semantic-Geometric Collaboration"
title_zh: PRISM：通过物理驱动噪声解耦与语义-几何协作学习真实深度
authors: "Xiujian Liang, Jiacheng Liu, Mingyang Sun, Qichen He, Anda Cheng, Cewu Lu, Jianhua Sun"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/9655ce373e592ae3473dc14dddd5cc2be47a3b47.pdf"
tags: ["query:mono-depth"]
score: 6.0
evidence: 结合3D视觉基础模型与噪声解耦的真实深度学习
tldr: 针对真实深度传感噪声复杂异质、理想仿真难以迁移的问题，提出物理驱动的噪声解耦范式，将整体噪声拆分为传感失效与测量不准两类并按物理来源分别处理。基于此构建PRISM三部分框架，蒸馏3D视觉基础模型并结合语义-几何协作学习真实深度。结果提升了仿真到真实的深度迁移效果，为真实场景深度估计提供更贴近物理的建模方式。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 真实深度传感噪声复杂异质，理想仿真难以迁移到真实场景。
method: 提出物理驱动噪声解耦范式，将噪声分为传感失效与测量不准并构建PRISM框架。
result: 通过蒸馏3D视觉基础模型与语义-几何协作提升真实深度学习的迁移效果。
conclusion: 为仿真到真实的深度建模提供更贴近物理的解决思路。
---

## Abstract
Real-world physical sensing exhibits complex, heterogeneous noise patterns that deviate significantly from idealized simulation, posing a fundamental bottleneck for sim-to-real transfer. Existing sensor modelings typically treat depth noise as a monolithic black-box process, overlooking the distinct physical mechanisms that govern different error modalities. In this work, we introduce a physics-grounded paradigm that disentangles monolithic noise into two complementary modalities: sensing invalidation and measurement inaccuracy, enabling a tailored treatment of noise sources based on their physical origins. Building on this insight, we propose PRISM, a tripartite framework that distills 3D Visual Foundation Model features as rich spatial-semantic priors for physics-based reasoning. To address the inherent sparsity and class imbalance of invalidation regions, we develop Hierarchical Positive-Prioritized Supervision, integrating multi-scale positive-weighted objectives with a positive-preserving dynamic hard mining strategy to enforce precise artifact delineation. Extensive benchmarks demonstrate that PRISM achieves state-of-the-art fidelity in noisy depth synthesis. Furthermore, downstream robotic experiments show that PRISM facilitates a 92.1% average success rate in the real world, marking a significant improvement over monolithic baselines.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
结合3D视觉基础模型与噪声解耦的真实深度学习。

### 2. 核心内容
针对真实深度传感噪声复杂异质、理想仿真难以迁移的问题，提出物理驱动的噪声解耦范式，将整体噪声拆分为传感失效与测量不准两类并按物理来源分别处理。基于此构建PRISM三部分框架，蒸馏3D视觉基础模型并结合语义-几何协作学习真实深度。结果提升了仿真到真实的深度迁移效果，为真实场景深度估计提供更贴近物理的建模方式。

### 3. 对应检索需求
depth foundation model。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=AnofTirXgv](https://openreview.net/forum?id=AnofTirXgv)
