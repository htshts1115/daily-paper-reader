---
title: Can Monocular Single-Depth Foundation Models Generate Multi-Depth Hypotheses?
title_zh: 单目单深度基础模型能否生成多深度假设？
authors: "Xiaohao Xu, Feng Xue, Xiang Li, Haowei Li, Shusheng Yang, Tianyi Zhang, Matthew Johnson-Roberson, Xiaonan Huang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=QU8rk0eZgp"
tags: ["query:mono-depth"]
score: 9.0
evidence: 研究单目深度基础模型在透明与多层场景中生成多深度假设的能力
tldr: 单目深度基础模型通常按每条光线仅对应一个表面的假设训练，因此在透明物体和多层场景中容易失效。本文追问单深度模型能否生成多深度假设，并发现其确定性输出下潜藏着多层几何结构。为此提出拉普拉斯视觉提示这一轻量输入空间扰动，诱导模型输出互补的深度假设。研究揭示了被训练目标掩盖的多层深度能力，为透明与多层场景感知提供了新途径。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 现有单目深度基础模型默认每条光线只与一个表面相交，难以处理透明物体和多层场景中的深度歧义。
method: 提出拉普拉斯视觉提示，通过对输入空间施加轻量扰动，激发模型潜在的多层深度结构并生成互补深度假设。
result: 研究发现单深度基础模型的确定性输出下存在可被提示激活的多层几何，能够生成多个互补深度假设。
conclusion: 该工作说明单深度模型具备未被训练目标显式利用的多深度能力，为透明与多层场景深度理解提供新思路。
---

## Abstract
Monocular depth foundation models underpin modern 3D perception, yet they are mainly trained under a restrictive paradigm that predicts a single deterministic depth value per pixel. This formulation assumes that every image ray intersects only one surface, an assumption that fails in transparent or multi-layer scenes. This raises our central question: can models built for single-depth prediction generate multi-depth hypotheses? We find that they can. Beneath their deterministic outputs lies latent multi-layer structure, a hidden geometry obscured by the training objective rather than absent from the model itself. To uncover it, we introduce Laplacian Visual Prompting (LVP), a lightweight input-space perturbation that elicits complementary depth hypotheses from a frozen model without retraining. On our new MD-3k benchmark of ambiguous scenes, LVP consistently decouples foreground and background layers, showing that a single off-the-shelf depth foundation model can be reprogrammed into a multi-hypothesis estimator. These results reveal that the geometric capacity of depth foundation models is richer than their standard outputs suggest, and open a new path toward probing and harnessing hidden representations for more complete 3D understanding under ambiguity.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
研究单目深度基础模型在透明与多层场景中生成多深度假设的能力。

### 2. 核心内容
单目深度基础模型通常按每条光线仅对应一个表面的假设训练，因此在透明物体和多层场景中容易失效。本文追问单深度模型能否生成多深度假设，并发现其确定性输出下潜藏着多层几何结构。为此提出拉普拉斯视觉提示这一轻量输入空间扰动，诱导模型输出互补的深度假设。研究揭示了被训练目标掩盖的多层深度能力，为透明与多层场景感知提供了新途径。

### 3. 对应检索需求
monocular depth estimation for thin structures transparent objects and handheld objects。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=QU8rk0eZgp](https://openreview.net/forum?id=QU8rk0eZgp)
