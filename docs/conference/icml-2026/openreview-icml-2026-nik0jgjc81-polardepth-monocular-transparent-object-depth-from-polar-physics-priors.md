---
title: "PolarDepth: Monocular Transparent Object Depth from Polar-Physics Priors"
title_zh: PolarDepth：基于偏振物理先验的单目透明物体深度估计
authors: "Wen Dong, Haiyang Mei, Yinglian Ji, Zijun Zhang, Wenyuan Zhang, Pengwei Luo, Bo Dong, Shengfeng He, Xin Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/1063ddd8399d0eb584a2d4d0aaa55435c1732d8d.pdf"
tags: ["query:mono-depth"]
score: 8.0
evidence: 利用偏振先验的单目透明物体深度估计
tldr: 透明物体因折射与透射使RGB深度线索失效，是单目深度估计的长期难题。本文提出单目框架PolarDepth，联合RGB与线偏振度、偏振角输入，同时估计稠密深度并定位透明区域。方法从偏振测量中估计折射率、天顶角与方位角，将其作为物理先验嵌入网络，在缺乏纹理区域仍提供可靠几何线索。实验显示该框架在透明区域深度估计上优于纯RGB方案，为透明物体几何感知提供了物理驱动的解决思路。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 透明物体区域因折射和光透射使RGB深度线索失效，透明物体单目深度估计仍是长期未解的难题。
method: 提出PolarDepth，融合RGB与线偏振度、偏振角输入，由偏振估计折射率及天顶角、方位角并作为物理先验嵌入网络。
result: 该框架可同时输出稠密深度并定位透明区域，在缺乏纹理的区域仍能获得较可靠的几何深度估计。
conclusion: 为透明物体单目深度估计提供了偏振物理先验驱动的方案，提升了透明区域几何感知的可靠性。
---

## Abstract
Depth estimation for transparent objects remains a fundamental challenge, as RGB-based cues often fail in regions affected by refraction and light transmission. Polarization provides physically grounded information related to surface orientation and material properties, offering reliable geometric cues even in the absence of texture. In this work, we introduce PolarDepth, a monocular framework that incorporates both RGB and polarization inputs, including the degree and angle of linear polarization (DoLP and AoLP), to estimate dense depth and localize transparent regions. PolarDepth injects polarization-derived physical priors by estimating the refractive index, zenith angle, and azimuth angle from polarization measurements and embedding them into an implicit geometric representation that constrains depth inference in ambiguous transparent regions. To support model development and evaluation, we introduce PTOD, a dataset with synchronized RGB, polarization, and depth data and manually annotated transparent region masks. Experimental results demonstrate that PolarDepth achieves state-of-the-art performance in transparent object depth estimation. The findings highlight the effectiveness of embedding polarization-derived physical priors into learned representations for robust perception in complex visual environments.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用偏振先验的单目透明物体深度估计。

### 2. 核心内容
透明物体因折射与透射使RGB深度线索失效，是单目深度估计的长期难题。本文提出单目框架PolarDepth，联合RGB与线偏振度、偏振角输入，同时估计稠密深度并定位透明区域。方法从偏振测量中估计折射率、天顶角与方位角，将其作为物理先验嵌入网络，在缺乏纹理区域仍提供可靠几何线索。实验显示该框架在透明区域深度估计上优于纯RGB方案，为透明物体几何感知提供了物理驱动的解决思路。

### 3. 对应检索需求
monocular depth estimation for thin structures transparent objects and handheld objects。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=nIK0JgJc81](https://openreview.net/forum?id=nIK0JgJc81)
