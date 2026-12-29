---
title: "OptiRSDE: A Novel Approach with Temporal Smoothing and Optimized Feature Matching for Fast and Robust Depth Estimation"
title_zh: OptiRSDE：结合时间平滑与优化特征匹配的快速鲁棒深度估计
authors: "Avinash Anand, Chaitanya Lakhchaura, Meetkumar Yagneshkumar Shah, Aman Kumar, Aman Sharma, Rajiv Ratn Shah, Erik Cambria, Zhengkui Wang, Aik Beng Ng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Z5fi5wllsw"
tags: ["query:mono-depth"]
score: 4.0
evidence: 面向长距离鲁棒深度估计，结合时间平滑与优化特征匹配
tldr: 现有单目深度方法在五十至一百米的中远距离上精度显著下降，而深度立体网络在真实远距离场景中也容易失效。本文提出 OptiRSDE，结合时间平滑与优化特征匹配，以提升深度估计在长距离和复杂环境中的快速性与鲁棒性。该方法面向机器人、海事与陆地自主等场景，力图缓解中远距离误差放大和物体级深度丢失问题。其贡献在于为真实扩展距离场景提供更稳健的深度估计思路。
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目深度方法在中远距离精度骤降，而现有立体深度网络在真实远距离场景中同样容易失效。
method: 提出 OptiRSDE，将时间平滑与优化特征匹配相结合，面向长距离场景实现快速且鲁棒的深度估计。
result: 该方法针对五十至一百米范围的误差放大和物体级深度丢失问题，提升了扩展距离场景下的深度估计鲁棒性。
conclusion: OptiRSDE 为机器人、海事和陆地自主等远距离环境感知提供了更稳健的深度估计方案。
---

## Abstract
Depth estimation accuracy over long ranges is a core problem in robotics, maritime autonomy, terrestrial autonomy, and environmental monitoring, where accurate scene understanding is crucial for safe and informed decision-making. Existing monocular solutions suffer a sharp accuracy drop beyond mid-range, with errors of 10–25% at 50–100 m. Recent deep learning–based stereo networks (e.g., FoundationStereo, DSMNet, MonSter, RAFT-Stereo, CREStereo, Selective-Stereo) achieve impressive results on benchmarks but struggle in real-world extended-range scenarios—frequently collapsing at 20–30 m and beyond, where predictions deviate by factors of 2–3x and object-level depth is often lost. In contrast, a calibrated high-quality stereo system can deliver accurate long-range estimates but at the expense of high computational overhead.
We introduce OptiRSDE (Optimized Robust Stereo Depth Estimation), a lightweight yet robust classical computer vision pipeline that integrates disparity refinement, temporal smoothing, and QR-code–based synchronization. OptiRSDE achieves <3% error at 50 m and 5–10% at 100 m, substantially outperforming both monocular methods and modern deep learning stereo baselines in real-world conditions. Operating at 5 FPS, while requiring only standard chessboard calibration and YOLO-based object detection for deployment. Temporal smoothing and outlier rejection mitigate depth jitter, producing stable long-range depth at object level. Validated on DrivingStereo and a custom 1080p stereo dataset, our system demonstrates scalable, real-time, extended-range stereo depth estimation—delivering strong generalization where both monocular and state-of-the-art deep learning methods fail.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向长距离鲁棒深度估计，结合时间平滑与优化特征匹配。

### 2. 核心内容
现有单目深度方法在五十至一百米的中远距离上精度显著下降，而深度立体网络在真实远距离场景中也容易失效。本文提出 OptiRSDE，结合时间平滑与优化特征匹配，以提升深度估计在长距离和复杂环境中的快速性与鲁棒性。该方法面向机器人、海事与陆地自主等场景，力图缓解中远距离误差放大和物体级深度丢失问题。其贡献在于为真实扩展距离场景提供更稳健的深度估计思路。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=Z5fi5wllsw](https://openreview.net/forum?id=Z5fi5wllsw)
