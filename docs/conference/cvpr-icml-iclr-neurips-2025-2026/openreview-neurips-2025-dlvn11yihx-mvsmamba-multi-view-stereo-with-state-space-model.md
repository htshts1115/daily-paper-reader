---
title: "MVSMamba: Multi-View Stereo with State Space Model"
title_zh: MVSMamba：基于状态空间模型的多视图立体
authors: "Jianfei Jiang, Qiankun Liu, Hongyuan Liu, Haochen Yu, Liyong Wang, Jiansheng Chen, Huimin Ma"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=DLVn11YIHx"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 基于Mamba的线性复杂度多视图立体匹配，面向高效匹配
tldr: 针对Transformer多视图立体方法计算复杂度随视图规模平方增长、难以兼顾精度与效率的问题，论文提出首个基于Mamba的多视图立体网络MVSMamba。它利用状态空间模型的全局建模能力和线性复杂度，在最小计算开销下聚合全局特征，并设计参考中心动态Mamba模块以充分挖掘匹配能力。该方法在保持多视图立体匹配性能的同时显著降低计算负担，为实时高效立体感知提供新架构。
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: Transformer多视图立体方法存在二次复杂度，难以在性能与效率之间取得平衡。
method: 提出首个Mamba多视图立体网络MVSMamba，并设计参考中心动态Mamba模块进行全局特征聚合。
result: 以线性复杂度和最小计算开销实现高效全局特征聚合，缓解立体匹配的性能效率矛盾。
conclusion: 为高效多视图立体匹配提供基于状态空间模型的新方向。
---

## Abstract
Robust feature representations are essential for learning-based Multi-View Stereo (MVS), which relies on accurate feature matching. Recent MVS methods leverage Transformers to capture long-range dependencies based on local features extracted by conventional feature pyramid networks. However, the quadratic complexity of Transformer-based MVS methods poses challenges to balance performance and efficiency. Motivated by the global modeling capability and linear complexity of the Mamba architecture, we propose MVSMamba, the first Mamba-based MVS network. MVSMamba enables efficient global feature aggregation with minimal computational overhead. To fully exploit Mamba's potential in MVS, we propose a Dynamic Mamba module (DM-module) based on a novel reference-centered dynamic scanning strategy, which enables: (1)  Efficient intra- and inter-view feature interaction from the reference to source views, (2) Omnidirectional multi-view feature representations, and (3) Multi-scale global feature aggregation. Extensive experimental results demonstrate MVSMamba outperforms state-of-the-art MVS methods on the DTU dataset and the Tanks-and-Temples benchmark with both superior performance and efficiency. The source code is available at https://github.com/JianfeiJ/MVSMamba.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于Mamba的线性复杂度多视图立体匹配，面向高效匹配。

### 2. 核心内容
针对Transformer多视图立体方法计算复杂度随视图规模平方增长、难以兼顾精度与效率的问题，论文提出首个基于Mamba的多视图立体网络MVSMamba。它利用状态空间模型的全局建模能力和线性复杂度，在最小计算开销下聚合全局特征，并设计参考中心动态Mamba模块以充分挖掘匹配能力。该方法在保持多视图立体匹配性能的同时显著降低计算负担，为实时高效立体感知提供新架构。

### 3. 对应检索需求
lightweight stereo matching for real time depth estimation on mobile devices。

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=DLVn11YIHx](https://openreview.net/forum?id=DLVn11YIHx)
