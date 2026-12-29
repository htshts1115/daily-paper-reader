---
title: Focusable Monocular Depth Estimation
title_zh: 可聚焦的单目深度估计
authors: "Yuxin Du, Tao Lin, Zile Zhong, Runting Li, Xiyao Chen, Jiting Liu, Chenglin Liu, Yingcong Chen, Yuqian Fu, Bo Zhao"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=LTHElHJrAh"
tags: ["query:mono-depth"]
score: 9.0
evidence: 基于提示条件的区域感知单目相对深度估计
tldr: 现有单目深度基础模型采用统一逐像素优化，难以区分用户指定或任务相关区域与背景上下文。论文提出可聚焦单目深度估计任务及FocusDepth框架，通过框或文本提示和多尺度空间对齐融合引导模型关注目标区域。该设定要求优先保证前景深度精度、锐利边界过渡和全局场景几何一致性。其贡献在于将区域感知引入相对深度预测，为主体背景层次和关键目标的精细判断提供新范式。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有单目深度基础模型采用统一逐像素目标，难以区分用户指定或任务相关区域与周围背景上下文。
method: 提出FocusDepth提示条件相对深度框架，利用框或文本提示以及多尺度空间对齐融合引导模型聚焦目标区域。
result: 该任务要求优先提升前景目标区域的深度精度并保持锐利边界过渡和全局场景几何一致性。
conclusion: 为单目相对深度估计引入可聚焦的区域级建模范式，有助于主体背景层次和关键目标的精细判断。
---

## Abstract
Monocular depth foundation models generalize well across scenes, yet they are typically optimized with uniform pixel-wise objectives that do not distinguish user-specified or task-relevant target regions from the surrounding context. We therefore introduce Focusable Monocular Depth Estimation (FDE), a region-aware depth estimation task in which, given a specified target region, the model is required to prioritize foreground depth accuracy, preserve sharp boundary transitions, and maintain coherent global scene geometry. To prioritize task-critical region modeling, we propose FocusDepth, a prompt-conditioned monocular relative depth estimation framework that guides depth modeling to focus on target regions via box/text prompts. The core Multi-Scale Spatial-Aligned Fusion (MSSA) in FocusDepth spatially aligns multi-scale features from Segment Anything Model 3 to the Depth Anything family and injects them through scale-specific, gated conditional fusion. This enables dense prompt cue injection without disrupting geometric representations, thereby endowing the depth estimation model with focused perception capability. To study FDE, we establish FDE-Bench, a target-centric monocular relative depth benchmark built from image-target-depth triplets across five datasets, containing 252.9K/72.5K train/val triplets and 972 categories spanning real-world and embodied simulation environments. On FDE-Bench, FocusDepth consistently improves over globally fine-tuned DA2/DA3 baselines under both box and text prompts, with the largest gains appearing in target boundary and foreground regions while preserving global scene geometry. Ablations show that MSSA's spatial alignment is the key design factor, as disrupting prompt-geometry correspondence increases AbsRel by up to 13.8%.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于提示条件的区域感知单目相对深度估计。

### 2. 核心内容
现有单目深度基础模型采用统一逐像素优化，难以区分用户指定或任务相关区域与背景上下文。论文提出可聚焦单目深度估计任务及FocusDepth框架，通过框或文本提示和多尺度空间对齐融合引导模型关注目标区域。该设定要求优先保证前景深度精度、锐利边界过渡和全局场景几何一致性。其贡献在于将区域感知引入相对深度预测，为主体背景层次和关键目标的精细判断提供新范式。

### 3. 对应检索需求
relative depth prediction。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=LTHElHJrAh](https://openreview.net/forum?id=LTHElHJrAh)
