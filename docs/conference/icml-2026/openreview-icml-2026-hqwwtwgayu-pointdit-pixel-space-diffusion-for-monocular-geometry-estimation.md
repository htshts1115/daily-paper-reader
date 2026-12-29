---
title: "PointDiT: Pixel-Space Diffusion for Monocular Geometry Estimation"
title_zh: PointDiT：用于单目几何估计的像素空间扩散
authors: "Haofei Xu, Rundi Wu, Philipp Henzler, Nikolai Kalischek, Michael Oechsle, Fabian Manhardt, Marc Pollefeys, Andreas Geiger, Federico Tombari, Michael Niemeyer"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/859969c4505c940b506d06cb01ee1bce1e5d07d0.pdf"
tags: ["query:mono-depth"]
score: 7.0
evidence: 基于点图像素空间扩散的单目几何估计
tldr: 针对现有单图3D重建依赖复杂混合架构或潜空间扩散模型的问题，提出极简像素空间扩散Transformer，直接基于普通ViT在原始3D点图块上操作，并以DINOv3图像token为条件，从头训练扩散骨干而无需点图分词器。实验表明该简化方案在单目几何估计上取得有竞争力的结果，说明复杂架构与损失并非必要，为单目深度与几何估计提供更简洁的范式。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 现有单图3D重建依赖复杂混合架构或潜空间扩散，流程繁琐。
method: 提出极简像素空间扩散Transformer，直接在原始3D点图块上操作并以DINOv3图像token为条件。
result: 从头训练无需点图分词器，在单目几何估计上取得有竞争力的结果。
conclusion: 表明复杂架构与损失并非必要，为单目几何估计提供简洁范式。
---

## Abstract
State-of-the-art single-image 3D reconstruction methods often rely on complex hybrid architectures and loss functions (e.g., MoGe), or necessitate compressing geometry into latent spaces (e.g., GeometryCrafter) to leverage pre-trained latent diffusion models. In this work, we demonstrate that such architectural overhead and intricate loss formulations are unnecessary. We introduce a minimalist pixel-space Diffusion Transformer built on a plain ViT, which operates directly on raw 3D point map patches and is conditioned on image tokens from a pre-trained DINOv3. Unlike existing latent diffusion-based approaches, we train our diffusion backbone entirely from scratch, eliminating the need for point map tokenizers. We show that this streamlined approach yields results superior to complex latent-based diffusion models while remaining significantly simpler than hybrid alternatives. Notably, our model produces sharper geometric structures and achieves significantly better results on highly ambiguous regions, such as transparent objects.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于点图像素空间扩散的单目几何估计。

### 2. 核心内容
针对现有单图3D重建依赖复杂混合架构或潜空间扩散模型的问题，提出极简像素空间扩散Transformer，直接基于普通ViT在原始3D点图块上操作，并以DINOv3图像token为条件，从头训练扩散骨干而无需点图分词器。实验表明该简化方案在单目几何估计上取得有竞争力的结果，说明复杂架构与损失并非必要，为单目深度与几何估计提供更简洁的范式。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=hQWwTWGAyu](https://openreview.net/forum?id=hQWwTWGAyu)
