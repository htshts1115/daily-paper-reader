---
title: Decoupling Bidirectional Geometric Representations of 4D cost volume via 2D convolution
title_zh: 通过二维卷积解耦四维代价体的双向几何表征
authors: "Xiaobao Wei, Changyong Shu, Zhaokun Yue, Junda Cheng, Chang Huang, Weiwei Liu, Shuai Yang, Lirong.Yang, Gao peng, zhang wenbin, GaochaoZhu, ChengXiangWang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=4siOgDfJn1"
tags: ["query:stereo-depth"]
score: 9.0
evidence: 面向移动端部署的轻量纯二维卷积实时立体匹配
tldr: 现有高性能实时立体匹配方法通常依赖对四维代价体进行三维正则化，计算开销大且不利于移动设备部署；而基于二维正则化的方法在病态区域表现不足。本文提出解耦四维代价体双向几何表征的DBStereo网络，仅使用纯二维卷积，并设计轻量级解耦双向几何聚合模块分别捕获空间与视差表征。通过解耦学习，该方法在保持实时性能的同时提升了匹配效果，为移动端立体深度估计提供了可部署方案。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 现有实时立体匹配依赖三维正则化四维代价体，难以部署到移动设备，而二维正则化方法在病态区域性能不足。
method: 提出纯二维卷积网络DBStereo，设计轻量级解耦双向几何聚合模块分别建模空间与视差表征。
result: 通过解耦学习实现实时立体匹配性能，并保持对移动设备友好的轻量部署特性。
conclusion: 为资源受限平台上的实时双目深度估计提供了高效且可部署的立体匹配方案。
---

## Abstract
High-performance real-time stereo matching methods invariably rely on 3D regularization of the 4D cost volume, which is unfriendly to mobile devices.
While methods based on 2D regularization of 3D cost volume struggles in ill-posed regions.
In this paper, we propose Decoupling  Bidirectional Geometric Representations of 4D cost volume and present a deployment-friendly network DBStereo, which is based on pure 2D convolutions. 
Specifically, we first provide a thorough analysis of the decoupling characteristics of 4D cost volume. And design a lightweight decoupled bidirectional geometry aggregation block to capture spatial and disparity representation respectively.
Through decoupled learning, our approach  achieves real-time performance and impressive accuracy simultaneously.
Extensive experiments demonstrate that our proposed DBStereo outperforms all existing aggregation-based methods in both  inference time and accuracy, even surpassing the iterative-based methods such as RAFT-Stereo and IGEV-Stereo.
Our study breaks the empirical design of using 3D convolution for 4D cost volume and provides a simple yet strong baseline, i.e., the proposed decoupled aggregation paradigm, to facilitate further study.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向移动端部署的轻量纯二维卷积实时立体匹配。

### 2. 核心内容
现有高性能实时立体匹配方法通常依赖对四维代价体进行三维正则化，计算开销大且不利于移动设备部署；而基于二维正则化的方法在病态区域表现不足。本文提出解耦四维代价体双向几何表征的DBStereo网络，仅使用纯二维卷积，并设计轻量级解耦双向几何聚合模块分别捕获空间与视差表征。通过解耦学习，该方法在保持实时性能的同时提升了匹配效果，为移动端立体深度估计提供了可部署方案。

### 3. 对应检索需求
lightweight stereo matching for real time depth estimation on mobile devices。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=4siOgDfJn1](https://openreview.net/forum?id=4siOgDfJn1)
