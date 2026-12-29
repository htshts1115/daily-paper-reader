---
title: Benchmarking Stereo Geometry Estimation in the Wild
title_zh: 野外场景双目几何估计基准评测
authors: "Jeff Tan, Nikhil Varma Keetha, Yifei Liu, Shubham Tulsiani, Deva Ramanan"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=f712X9xyjc"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 基准测试揭示双目方法在非理想标定的真实双目对上性能明显下降
tldr: 现有双目基准测试依赖精细标定的理想双目图像对，难以反映真实野外场景中的标定误差与几何偏差。为此本文提出StereoBench，在统一的深度评估协议下对双目、单目与多视几何方法共26个变体和10个数据集进行系统评测。结果显示双目方法在高质量基准与合成数据上表现良好，但在真实场景数据上性能显著下降，甚至不如部分单目方法。该工作揭示了理想标定假设下的评测鸿沟，为鲁棒双目几何估计提供了更贴近实际的评估基准。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 标准双目基准依赖精细标定的理想图像对，与真实野外拍摄条件差距较大，缺少可靠的评测手段。
method: 提出StereoBench基准，在统一深度评估协议下组织26个方法变体与10个数据集，系统评测双目、单目与多视几何方法。
result: 双目方法在高质量基准和合成数据上表现良好，但在真实场景数据上性能大幅下降，甚至低于部分单目方法。
conclusion: 该基准暴露了理想标定假设下的评测缺口，为面向真实条件的双目几何估计研究提供了统一评测平台。
---

## Abstract
We study the recent progress on stereo geometry estimation in the wild. Although recent stereo methods have achieved impressive benchmark results, the standard stereo benchmarks invest tremendous efforts into obtaining high-quality and perfectly calibrated stereo pairs, which is difficult to obtain in practice from in-the-wild settings. To address this in-the-wild evaluation gap, we introduce StereoBench, a benchmark for stereo, monocular, and multi-view geometry estimation methods comprising 26 method variants and 10 datasets within a unified depth-based evaluation protocol. Our findings reveal that although stereo methods perform well on high-quality benchmarks and out-of-domain synthetic data, they perform quite poorly on real-world data: even monocular methods with access to strictly less information often do better. We find that classic approaches for online stereo rectification cannot address this gap: instead, a far more effective strategy is to repurpose feed-forward multi-view geometry networks (such as VGGT) for calibration-robust stereo prediction, significantly outperforming dedicated stereo networks in the real world. We hope that our benchmark reveals crucial insights on robust stereo depth estimation in the wild that generalizes outside the domain of high-quality synthetic and benchmark inputs.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基准测试揭示双目方法在非理想标定的真实双目对上性能明显下降。

### 2. 核心内容
现有双目基准测试依赖精细标定的理想双目图像对，难以反映真实野外场景中的标定误差与几何偏差。为此本文提出StereoBench，在统一的深度评估协议下对双目、单目与多视几何方法共26个变体和10个数据集进行系统评测。结果显示双目方法在高质量基准与合成数据上表现良好，但在真实场景数据上性能显著下降，甚至不如部分单目方法。该工作揭示了理想标定假设下的评测鸿沟，为鲁棒双目几何估计提供了更贴近实际的评估基准。

### 3. 对应检索需求
unrectified stereo matching robust to calibration and rectification errors。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=f712X9xyjc](https://openreview.net/forum?id=f712X9xyjc)
