---
title: Diffusion-Based Photorealistic Bokeh Rendering for Mobile Devices
title_zh: 面向移动设备的扩散式真实感虚化渲染
authors: "Linxiao Shi, Siming Zheng, Zerong Wang, Hao Zhang, Jinwei Chen, Bo Li, Shifeng Chen, Peng-Tao Jiang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=iqNqMYXGxz"
tags: ["query:mono-depth"]
score: 8.0
evidence: 面向移动摄影的真实感虚化渲染，与人像景深虚化需求紧密相关
tldr: 移动设备因小光圈难以获得浅景深虚化效果，而高倍数字变焦图像分辨率低、细节退化，现有学习式虚化方法处理困难且需额外预处理导致误差累积。本文提出基于扩散模型的真实感虚化渲染方法，在统一流程中提升输入质量并生成逼真虚化效果。该工作直接服务于移动摄影中的人像虚化与景深层次表现需求。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 移动设备受小光圈限制难以实现浅景深虚化，高倍变焦输入质量退化。
method: 提出基于扩散模型的统一框架，联合处理输入质量提升与真实感虚化渲染。
result: 避免了额外预处理流程带来的低效与误差累积，生成逼真虚化效果。
conclusion: 该工作直接支撑移动端人像虚化与景深层次应用需求。
---

## Abstract
Photographs captured by mobile devices are often constrained by physical limitations, \textit{i.e.}, small apertures, making it challenging to achieve the bokeh effects of shallow depth-of-field. Although previous work has primarily focused on learning-based methods to simulate bokeh effects for mobile images, they still face challenges when processing photos captured at high digital zoom levels on mobile devices, which often suffer from reduced resolution and degraded details. Therefore, it is still necessary to improve the quality of these inputs before creating the photorealistic bokeh effects, but this requirement will introduce inefficiencies in the workflow and lead to unnecessary error accumulation. To address the aforementioned issues, we propose MagicBokeh, a unified diffusion-based framework that improves both the quality and efficiency of bokeh rendering for high-zoom mobile photography. With the help of the proposed alternative training strategy and focus-aware mask attention, our approach achieves a unified optimization of bokeh rendering and super-resolution, thus improving both the controllability and quality of mobile bokeh rendering. Additionally, we further optimize depth estimation on low-quality images by degradation-aware depth module. Experiments demonstrate that MagicBokeh efficiently simulates high-quality bokeh effects under complex backgrounds, especially for digital zoom inputs from mobile devices. Code will be made publicly available.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向移动摄影的真实感虚化渲染，与人像景深虚化需求紧密相关。

### 2. 核心内容
移动设备因小光圈难以获得浅景深虚化效果，而高倍数字变焦图像分辨率低、细节退化，现有学习式虚化方法处理困难且需额外预处理导致误差累积。本文提出基于扩散模型的真实感虚化渲染方法，在统一流程中提升输入质量并生成逼真虚化效果。该工作直接服务于移动摄影中的人像虚化与景深层次表现需求。

### 3. 对应检索需求
monocular depth estimation for portrait bokeh and mobile photography。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=iqNqMYXGxz](https://openreview.net/forum?id=iqNqMYXGxz)
