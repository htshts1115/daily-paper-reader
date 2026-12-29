---
title: Learning to Discriminate Scene Structures Makes Self-Supervised Depth Learning Scalable
title_zh: 学习判别场景结构使自监督深度估计学习具备可扩展性
authors: "Mengtan Zhang, Yuchuan Cui, Yu Ma, Zizhan Guo, Wei Ye, Rui Fan"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=jW8Zbqy3Dr"
tags: ["query:mono-depth"]
score: 8.0
evidence: 自监督单目深度估计及其在多样场景上的跨域泛化
tldr: 自监督单目深度估计有望借助无标注数据扩展，但现有方法在多样场景训练时往往编码数据集特有的结构偏置，引发跨域优化冲突与性能退化。本文提出MaSS框架，将结构表征通路与上下文特征显式解耦，并以新颖的场景结构判别目标引导学习可泛化的布局感知几何表征。实验表明该设计有效缓解了跨域优化冲突，使自监督深度学习能够随数据多样化而扩展，显著提升了跨场景泛化能力。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 自监督单目深度估计在多样场景下易编码数据集特定的结构偏置，导致跨域优化冲突与性能退化。
method: 提出MaSS框架，将结构表征通路与上下文特征显式解耦，并用场景结构判别目标引导学习可泛化的布局感知表征。
result: 该框架缓解了跨域优化冲突，使自监督深度学习在多样化数据上具备更好的可扩展性与泛化表现。
conclusion: 说明显式判别场景结构是让自监督深度估计随无标注数据规模扩展的关键。
---

## Abstract
Self-supervised monocular depth estimation is appealing for its potential to scale with unlabeled data, yet existing methods often degrade when trained on diverse scenes. This study finds that, under self-supervision, models tend to encode dataset-specific structural biases rather than transferable scene geometry, leading to cross-domain optimization conflicts. To address this issue, this study proposes the MaSS framework, aiming to make self-supervised depth learning scalable to diverse data. MaSS introduces a dedicated structural representation pathway explicitly decoupled from contextual features, which is guided by a novel scene-structure discrimination objective to learn generalized, layout-aware structural representations for depth decoding. Trained and evaluated on four diverse datasets, both individually and jointly, MaSS substantially outperforms prior self-supervised methods and is the first to consistently benefit from mixed-domain training. Zero-shot evaluation on eight additional datasets further demonstrates its remarkable generalizability, particularly on those entirely out-of-distribution scenes. The source code will be publicly available upon publication.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
自监督单目深度估计及其在多样场景上的跨域泛化。

### 2. 核心内容
自监督单目深度估计有望借助无标注数据扩展，但现有方法在多样场景训练时往往编码数据集特有的结构偏置，引发跨域优化冲突与性能退化。本文提出MaSS框架，将结构表征通路与上下文特征显式解耦，并以新颖的场景结构判别目标引导学习可泛化的布局感知几何表征。实验表明该设计有效缓解了跨域优化冲突，使自监督深度学习能够随数据多样化而扩展，显著提升了跨场景泛化能力。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=jW8Zbqy3Dr](https://openreview.net/forum?id=jW8Zbqy3Dr)
