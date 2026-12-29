---
title: Breaking Depth Estimation Models with Semantic Adversarial Attacks
title_zh: 用语义对抗攻击攻破深度估计模型
authors: "Adithya Narayan, Utkarsh Ojha, Justin Theiss, Aayush Prakash, Fernando De la Torre"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=m0vm5EcHMt"
tags: ["query:mono-depth"]
score: 4.0
evidence: 通过对抗视角变化压力测试单目深度估计模型的鲁棒性
tldr: 针对单目深度估计模型是否真能在任意场景中稳定输出准确深度的疑问，本文构建语义对抗攻击框架来检验其对相机视角变化的鲁棒性。方法利用可微渲染对三维资产进行攻击优化，从给定相机位姿出发反向传播调整旋转和平移参数以放大预测误差。实验在不同室内环境中对多种模型进行压力测试并揭示其失败模式；该工作为理解真实部署中的视角脆弱性提供了评估工具。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 尽管单目深度估计算法看似能为任意场景提供准确深度融合信息但其对相机视角变化的鲁棒性仍缺乏系统检验。
method: 构建基于可微渲染的语义对抗攻击框架通过反向传播优化相机的旋转和平移参数从而诱发室内环境中的深度融合预测错误。
result: 摘要显示该框架可在不同室内环境中压力测试多种深度融合模型并暴露其在视角变化下的失败案例具体数值未给出。
conclusion: 该研究揭示了当前融合模型的脆弱性并为评估和提升真实场景下的深度融合鲁棒性提供了攻击测试工具与方法基础。
---

## Abstract
Monocular depth estimation models have advanced significantly in recent years, where it seems as if they can provide accurate depth information for any arbitrary scene. In this work, we develop a framework to see if this indeed is true by stress-testing them in different indoor environments. Specifically, our goal is to study how robust various models are to changes in camera viewpoint. Rather than conducting an exhaustive search over all possible viewpoints in a scene, we employ adversarial attacks leveraging a differentiable rendering framework applied to 3D assets. By initializing from a given camera position, we optimize the camera’s rotation and translation parameters through backpropagation to update prediction errors. To ensure meaningful failure cases, we implement strategies that prevent trivial adversarial shortcuts. To make all of this possible, we also construct a dataset comprising of complex, efficiently renderable 3D assets, enabling rigorous evaluation of four recently published depth estimation models. The key insight from our experiments is that all of those models, including the very recent state-of-the-art, fail on the adversarial viewpoints discovered through our framework, i.e., their predictions deviate significantly from the ground-truth depth. Our work establishes a new robustness benchmark for monocular depth estimation task.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
通过对抗视角变化压力测试单目深度估计模型的鲁棒性。

### 2. 核心内容
针对单目深度估计模型是否真能在任意场景中稳定输出准确深度的疑问，本文构建语义对抗攻击框架来检验其对相机视角变化的鲁棒性。方法利用可微渲染对三维资产进行攻击优化，从给定相机位姿出发反向传播调整旋转和平移参数以放大预测误差。实验在不同室内环境中对多种模型进行压力测试并揭示其失败模式；该工作为理解真实部署中的视角脆弱性提供了评估工具。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=m0vm5EcHMt](https://openreview.net/forum?id=m0vm5EcHMt)
