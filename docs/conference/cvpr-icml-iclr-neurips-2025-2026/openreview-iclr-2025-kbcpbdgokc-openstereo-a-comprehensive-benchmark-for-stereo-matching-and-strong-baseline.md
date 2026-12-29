---
title: "OpenStereo: A Comprehensive Benchmark for Stereo Matching and Strong Baseline"
title_zh: OpenStereo：立体匹配综合基准与强基线
authors: "Xianda Guo, Chenming Zhang, Juntao Lu, Yiqun Duan, Yiqi Wang, Tian Yang, Zheng Zhu, Long Chen"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=kBcpBdGoKc"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 综合立体匹配基准与实用代码库
tldr: 针对立体匹配模型众多、实际应用时难以判断哪种架构合适且缺乏统一比较的问题，该工作构建面向实用性的综合基准与统一代码库。其整合十余种网络模型的训练和推理代码，并在一致条件下评估精度与效率。实验为实际场景中的模型选型提供可复现依据，推动立体匹配评估从单一刷榜转向可复现、可部署的系统级比较。
source: ICLR-2025-Public
selection_source: conference_retrieval
motivation: 针对立体匹配模型众多、实际部署时难以选择合适架构且缺乏统一比较的问题，构建面向实用性的综合基准。
method: 开发OpenStereo统一代码库，集成十余种立体匹配网络的训练与推理代码，并在统一设置下评估精度与效率。
result: 提供较完整的立体匹配模型集合和可复现评测，揭示不同架构在实用场景中的表现差异。
conclusion: 推动立体匹配研究从单一性能优化转向可复现、可部署的系统级基准评估。
---

## Abstract
Stereo matching aims to estimate the disparity between matching pixels in a stereo image pair, which is important to robotics, autonomous driving, and other computer vision tasks. Despite the development of numerous impressive methods in recent years, determining the most suitable architecture for practical application remains challenging. To address this gap, our paper introduces a comprehensive benchmark focusing on practical applicability rather than solely on individual models for optimized performance. Specifically, we develop a flexible and efficient stereo matching codebase, called \textbf{OpenStereo}. OpenStereo includes training and inference codes of more than 10 network models, making it, to our knowledge, the most complete stereo matching toolbox available. Based on OpenStereo, we conducted experiments and have achieved or surpassed the performance metrics reported in the original paper.
Additionally, we conduct an exhaustive analysis and deconstruction of recent developments in stereo matching through comprehensive ablative experiments. These investigations inspired the creation of \textbf{StereoBase}, a strong baseline model. Our StereoBase ranks 1\textsuperscript{st} on SceneFlow, KITTI 2015, 2012 (Reflective) among published methods and performs best across all metrics. In addition, StereoBase has strong cross-dataset generalization.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
综合立体匹配基准与实用代码库。

### 2. 核心内容
针对立体匹配模型众多、实际应用时难以判断哪种架构合适且缺乏统一比较的问题，该工作构建面向实用性的综合基准与统一代码库。其整合十余种网络模型的训练和推理代码，并在一致条件下评估精度与效率。实验为实际场景中的模型选型提供可复现依据，推动立体匹配评估从单一刷榜转向可复现、可部署的系统级比较。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：ICLR-2025-Public
- OpenReview：[https://openreview.net/forum?id=kBcpBdGoKc](https://openreview.net/forum?id=kBcpBdGoKc)
