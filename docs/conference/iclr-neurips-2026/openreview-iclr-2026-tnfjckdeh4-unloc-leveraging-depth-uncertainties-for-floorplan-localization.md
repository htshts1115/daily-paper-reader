---
title: "UnLoc: Leveraging Depth Uncertainties for Floorplan Localization"
title_zh: UnLoc：利用深度不确定性进行平面图定位
authors: "Matthias Wüest, Francis Engelmann, Ondrej Miksik, Marc Pollefeys, Daniel Barath"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=TNfjckDeh4"
tags: ["query:mono-depth"]
score: 4.0
evidence: 利用现成预训练单目深度模型并建模不确定性进行定位
tldr: 现有平面图定位方法缺少对深度预测不确定性的建模，且往往需要为每个环境单独训练深度网络。本文提出 UnLoc，将单目深度预测建模为显式概率分布，引入不确定性估计，并直接利用现成的预训练单目深度模型，从而摆脱逐环境训练并提升对未见空间的泛化能力。该工作表明通用单目深度模型的泛化性可有效服务于下游定位任务。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有平面图定位缺乏深度不确定性建模，且需逐环境训练深度网络。
method: 将单目深度预测建模为概率分布，并结合现成预训练深度模型进行定位。
result: 无需逐环境训练即可提升对未见空间的泛化能力。
conclusion: 通用单目深度模型的泛化能力可迁移至下游定位任务。
---

## Abstract
We propose UnLoc, an efficient data-driven solution for sequential camera localization within floorplans. Floorplan data is readily available, long-term persistent, and robust to changes in visual appearance. We address key limitations of recent methods, such as the lack of uncertainty modeling in depth predictions and the necessity for custom depth networks trained for each environment. We introduce a novel probabilistic model that incorporates uncertainty estimation, modeling depth predictions as explicit probability distributions. By leveraging off-the-shelf pre-trained monocular depth models, we eliminate the need to rely on per-environment-trained depth networks, enhancing generalization to unseen spaces. We evaluate UnLoc on large-scale synthetic and real-world datasets, demonstrating significant improvements over existing methods in terms of accuracy and robustness. Notably, we achieve $2.7$ times higher localization recall on long sequences (100 frames) and $42.2$ times higher on short ones (15 frames) than the state of the art on the challenging LaMAR HGE dataset.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用现成预训练单目深度模型并建模不确定性进行定位。

### 2. 核心内容
现有平面图定位方法缺少对深度预测不确定性的建模，且往往需要为每个环境单独训练深度网络。本文提出 UnLoc，将单目深度预测建模为显式概率分布，引入不确定性估计，并直接利用现成的预训练单目深度模型，从而摆脱逐环境训练并提升对未见空间的泛化能力。该工作表明通用单目深度模型的泛化性可有效服务于下游定位任务。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=TNfjckDeh4](https://openreview.net/forum?id=TNfjckDeh4)
