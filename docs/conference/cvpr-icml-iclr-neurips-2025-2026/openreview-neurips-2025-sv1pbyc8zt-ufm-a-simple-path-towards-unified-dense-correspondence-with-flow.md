---
title: "UFM: A Simple Path towards Unified Dense Correspondence with Flow"
title_zh: UFM：通向光流统一稠密对应的简单路径
authors: "Yuchen Zhang, Nikhil Varma Keetha, Chenwei Lyu, Bhuvan Jhamb, Yutian Chen, Yuheng Qiu, Jay Karhade, Shreyas Jha, Yaoyu Hu, Deva Ramanan, Sebastian Scherer, Wenshan Wang"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Sv1pbyc8ZT"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 面向宽基线匹配与光流的统一稠密对应
tldr: "针对宽基线稠密匹配与光流估计长期分离处理的问题，UFM提出统一流与匹配模型，用通用Transformer架构直接回归每个像素的二维流场，并在统一数据上训练共视像素。相比传统由粗到细的代价体方法，该模型训练更简单且对大位移更准确，在光流任务上比现有最优方法提升28%的精度。该结果表明统一建模范式可同时服务稠密对应和光流估计，为跨场景图像匹配提供更简洁的路径。"
source: NeurIPS-2025-Accepted
selection_source: conference_retrieval
motivation: 宽基线稠密对应与光流估计长期分开处理，尽管二者都旨在匹配两幅图像中的内容。
method: 提出统一光流与匹配模型，采用通用Transformer架构直接回归二维流场，并在统一数据上训练共视像素。
result: "与典型由粗到细的代价体方法相比，该模型更易训练，在大位移光流估计上更准确，准确率较当前最优方法提升28%。"
conclusion: 该工作表明统一稠密对应与光流建模可简化训练并提升大位移场景下的匹配性能。
---

## Abstract
Dense image correspondence is central to many applications, such as visual odometry, 3D reconstruction, object association, and re-identification. Historically, dense correspondence has been tackled separately for wide-baseline scenarios and optical flow estimation, despite the common goal of matching content between two images. In this paper, we develop a Unified Flow \& Matching model (UFM), which is trained on unified data for pixels that are co-visible in both source and target images. UFM uses a simple, generic transformer architecture that directly regresses the $(u,v)$ flow. It is easier to train and more accurate for large flows compared to the typical coarse-to-fine cost volumes in prior work. UFM is 28\% more accurate than state-of-the-art flow methods (Unimatch), while also having 62\% less error and 6.7x faster than dense wide-baseline matchers (RoMa). UFM is the first to demonstrate that unified training can outperform specialized approaches across both domains. This result enables fast, general-purpose correspondence and opens new directions for multi-modal, long-range, and real-time correspondence tasks.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向宽基线匹配与光流的统一稠密对应。

### 2. 核心内容
针对宽基线稠密匹配与光流估计长期分离处理的问题，UFM提出统一流与匹配模型，用通用Transformer架构直接回归每个像素的二维流场，并在统一数据上训练共视像素。相比传统由粗到细的代价体方法，该模型训练更简单且对大位移更准确，在光流任务上比现有最优方法提升28%的精度。该结果表明统一建模范式可同时服务稠密对应和光流估计，为跨场景图像匹配提供更简洁的路径。

### 3. 对应检索需求
unrectified stereo matching robust to calibration and rectification errors。

### 4. 来源与原文
- Source：NeurIPS-2025-Accepted
- OpenReview：[https://openreview.net/forum?id=Sv1pbyc8ZT](https://openreview.net/forum?id=Sv1pbyc8ZT)
