---
title: "SpikeStereoNet: A Brain-Inspired Framework for Stereo Depth Estimation from Spike Streams"
title_zh: SpikeStereoNet：一种受脑启发的脉冲流立体深度估计框架
authors: "Zhuoheng Gao, Yihao Li, Jiyao Zhang, Rui Zhao, Tong Wu, Hao Tang, Zhaofei Yu, Hao Dong, Guozhang Chen, Tiejun Huang"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=lPMPFeioCZ"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 双脉冲相机视点立体深度，非手机双摄小基线
tldr: 针对传统帧相机在快速变化场景中立体深度估计困难、脉冲数据缺乏专用算法与基准的问题，SpikeStereoNet 提出受脑启发的脉冲流立体深度框架，融合两个视点的原始脉冲流并通过循环脉冲神经网络迭代细化深度。研究还构建大规模合成脉冲数据集和真实基准来评估方法，展示了脉冲立体感知的可行性，但其面向脉冲相机而非手机小基线双摄，仅与双目深度主题存在方法层面关联。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 传统帧相机在快速变化场景中难以稳定进行立体深度估计，而脉冲数据缺少专用算法与基准。
method: 提出 SpikeStereoNet，融合双视点原始脉冲流，并用循环脉冲神经网络更新模块迭代细化深度。
result: 构建大规模合成脉冲流数据集和真实基准，验证了从原始脉冲流直接估计立体深度的可行性。
conclusion: 为脉冲相机立体感知提供算法与评测基础，但并不面向手机双摄小基线和校正误差场景。
---

## Abstract
Conventional frame-based cameras often struggle with stereo depth estimation in rapidly changing scenes. In contrast, bio-inspired spike cameras emit asynchronous events at microsecond-level resolution, providing an alternative sensing modality. However, existing methods lack specialized stereo algorithms and benchmarks tailored to the spike data. To address this gap, we propose SpikeStereoNet, a brain-inspired framework to estimate stereo depth directly from raw spike streams. The model fuses raw spike streams from two viewpoints and iteratively refines depth estimation through a recurrent spiking neural network (RSNN) update module. To benchmark our approach, we introduce a large-scale synthetic spike stream dataset and a real-world stereo spike dataset with dense depth annotations. SpikeStereoNet outperforms existing methods on both datasets by leveraging spike streams' ability to capture subtle edges and intensity shifts in challenging regions such as textureless surfaces and extreme lighting conditions. Furthermore, our framework exhibits strong data efficiency, maintaining high accuracy even with substantially reduced training data.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
双脉冲相机视点立体深度，非手机双摄小基线。

### 2. 核心内容
针对传统帧相机在快速变化场景中立体深度估计困难、脉冲数据缺乏专用算法与基准的问题，SpikeStereoNet 提出受脑启发的脉冲流立体深度框架，融合两个视点的原始脉冲流并通过循环脉冲神经网络迭代细化深度。研究还构建大规模合成脉冲数据集和真实基准来评估方法，展示了脉冲立体感知的可行性，但其面向脉冲相机而非手机小基线双摄，仅与双目深度主题存在方法层面关联。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=lPMPFeioCZ](https://openreview.net/forum?id=lPMPFeioCZ)
