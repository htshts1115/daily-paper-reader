---
title: Mixture-of-Gaussian Evidential Learning for Uncertainty-Aware Stereo Matching
title_zh: 面向不确定性感知双目匹配的混合高斯证据学习
authors: "Weide Liu, MINGRUI LI, wang xingxing, Lu Wang, Jun Cheng, Fayao Liu, Liang Cao, Xulei Yang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=85XC49ehJ1"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 面向弱纹理与遮挡区域的概率不确定性双目匹配
tldr: 现有双目匹配方法在弱纹理、遮挡和反光区域容易失效，且通常假设逐像素深度服从单峰高斯分布，难以刻画真实场景中的多峰不确定性。本文提出混合高斯证据学习框架，用多个受逆伽马先验约束的高斯分量建模每个像素的深度分布，并让网络预测相应参数。该框架能更准确地表达异方差与多峰特性，从而提升困难区域匹配质量与不确定性估计的可靠性。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 真实场景中弱纹理、遮挡和反光区域使双目匹配存在显著不确定性，而现有方法仅用单峰高斯建模逐像素深度分布，难以刻画多峰特性。
method: 提出证据学习框架，用受逆伽马先验正则化的多个高斯分量对每个像素建模混合高斯深度分布，并由网络预测相关参数。
result: 摘要指出该框架可更好刻画异方差与多峰深度分布；具体实验数值未在给定摘要中给出。
conclusion: 将单峰假设推广为混合高斯证据建模，为困难区域的双目匹配提供更可靠的不确定性表达。
---

## Abstract
Stereo matching remains a challenging task due to the presence of uncertainties in real-world data, particularly in textureless, occluded, or reflective regions. While existing methods incorporate uncertainty estimation into stereo matching for better performance, they typically assume a pixel-wise unimodal Gaussian distribution. However, the depth distributions in real-world scenarios are rarely unimodal, making the single-Gaussian assumption inadequate for modeling their heteroscedastic and multimodal characteristics. We address this limitation with a new evidential learning framework that models each pixel with a Gaussian mixture distribution. Each mixture component is regularized by an inverse-Gamma prior, and the network predicts pseudo-posterior mixture probabilities, enabling principled per-component uncertainty estimation. 
We evaluate our method on stereo matching by training on the Scene Flow dataset and testing on KITTI 2015 and Middlebury 2014. Experimental results consistently show that our approach outperforms baseline methods and achieves new state-of-the-art performance on both in-domain and cross-domain benchmarks, demonstrating the robustness and effectiveness of the proposed framework.
The code will be publicly released upon completion of the review process.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向弱纹理与遮挡区域的概率不确定性双目匹配。

### 2. 核心内容
现有双目匹配方法在弱纹理、遮挡和反光区域容易失效，且通常假设逐像素深度服从单峰高斯分布，难以刻画真实场景中的多峰不确定性。本文提出混合高斯证据学习框架，用多个受逆伽马先验约束的高斯分量建模每个像素的深度分布，并让网络预测相应参数。该框架能更准确地表达异方差与多峰特性，从而提升困难区域匹配质量与不确定性估计的可靠性。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=85XC49ehJ1](https://openreview.net/forum?id=85XC49ehJ1)
