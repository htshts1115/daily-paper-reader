---
title: "RayTun3R: Online Camera Adaptation in 3D Foundation Models"
title_zh: RayTun3R：三维基础模型中的在线相机自适应
authors: "Daniil Sinitsyn, Nikita Araslanov, Daniel Cremers"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=YusfyNZLcm"
tags: ["query:mono-depth"]
score: 7.0
evidence: 面向深度与位姿估计三维基础模型的轻量相机自适应
tldr: 针对 DUSt3R、MASt3R、VGGT 和 Depth Anything 3 等三维基础模型在鱼眼相机下深度与位姿估计显著退化的问题，RayTun3R 提出轻量相机自适应方法。该方法冻结预训练网络，仅学习位置编码和相机几何相关的轻量残差修正，并去除针孔假设。该方案以参数高效方式缓解针孔偏置，提升三维基础模型对非针孔相机的适应能力，为真实场景深度与位姿估计提供实用扩展。
source: NeurIPS-2026-Accepted
selection_source: conference_retrieval
motivation: 现有三维基础模型在针孔图像上表现强，但在鱼眼相机几何下深度和位姿估计会显著退化。
method: 冻结预训练网络，仅学习位置编码与相机几何相关的轻量残差修正，并去除针孔假设。
result: 以参数高效方式缓解针孔偏置，提升三维基础模型对鱼眼相机的适应能力。
conclusion: 为三维基础模型在非针孔相机上的在线适配提供了轻量方案。
---

## Abstract
Recent 3D foundation models, such as DUSt3R, MASt3R, VGGT, $\pi^3$, and Depth Anything 3, provide strong feed-forward depth and pose estimates on pinhole imagery, but degrade sharply under fisheye camera geometry. We show that this failure is partly caused by a pinhole camera bias in the positional encodings of pretrained 3D foundation models, and propose RayTun3R, a lightweight camera adaptation approach. It keeps the pretrained network fixed and adapts only lightweight components tied to token position and camera geometry. RayTun3R learns parameter-efficient residual corrections to absolute and rotary positional encodings, together with parameter-free tokenization and corrections to prediction-grid coordinates that remove residual pinhole assumptions. The resulting adapter contains only 10,752 trainable parameters and can be learned from a short temporal segment using geometric losses. Once adapted, RayTun3R transfers effectively to the remaining frames of the sequence without incurring additional runtime costs. Across diverse fisheye datasets with fields of view from $110^\circ$ to $200^\circ$, our adapter reduces rotation error by $2-12\times$ relative to the unadapted model, outperforms LoRA while using $\sim14\times$ fewer trainable parameters, improves pose over adaptation-free baselines while avoiding their multi-view inference cost, and remains competitive on depth accuracy.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向深度与位姿估计三维基础模型的轻量相机自适应。

### 2. 核心内容
针对 DUSt3R、MASt3R、VGGT 和 Depth Anything 3 等三维基础模型在鱼眼相机下深度与位姿估计显著退化的问题，RayTun3R 提出轻量相机自适应方法。该方法冻结预训练网络，仅学习位置编码和相机几何相关的轻量残差修正，并去除针孔假设。该方案以参数高效方式缓解针孔偏置，提升三维基础模型对非针孔相机的适应能力，为真实场景深度与位姿估计提供实用扩展。

### 3. 对应检索需求
depth foundation model。

### 4. 来源与原文
- Source：NeurIPS-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=YusfyNZLcm](https://openreview.net/forum?id=YusfyNZLcm)
