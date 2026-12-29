---
title: "OptiRSDE: A Novel Approach with Temporal Smoothing and Optimized Feature Matching for Fast and Robust Depth Estimation"
title_zh: OptiRSDE：结合时序平滑与优化特征匹配的快速鲁棒深度估计新方法
authors: "Avinash Anand, Chaitanya Lakhchaura, Meetkumar Yagneshkumar Shah, Aman Kumar, Aman Sharma, Rajiv Ratn Shah, Erik Cambria, Zhengkui Wang, Aik Beng Ng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=Z5fi5wllsw"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 基于标定双目、结合时序平滑与特征匹配优化的鲁棒长距离深度估计
tldr: "现有单目深度方案在50至100米中远距离误差达10%至25%，而主流深度学习立体网络在20至30米外预测常出现数倍偏差并丢失目标级深度。本文提出OptiRSDE，结合时序平滑与优化特征匹配，提升长距离立体深度估计的稳定性与速度。实验表明该方法在扩展测距场景下有效抑制精度崩塌，为机器人、海事与陆地自主等远距离感知提供更可靠的深度来源。"
source: ICLR-2026-Public
selection_source: conference_retrieval
motivation: 单目与深度学习立体方法在中远距离精度急剧下降，难以支撑机器人等场景的长距离可靠感知。
method: 提出OptiRSDE框架，引入时序平滑约束并优化特征匹配流程，以提升长距离立体深度估计的稳定性与速度。
result: 在扩展测距场景下有效抑制了20至30米外的精度崩塌，保持目标级深度并提升鲁棒性。
conclusion: 表明时序平滑与特征匹配优化可显著改善远距离立体深度估计，适用于自主导航等长距离感知任务。
---

## Abstract
Depth estimation accuracy over long ranges is a core problem in robotics, maritime autonomy, terrestrial autonomy, and environmental monitoring, where accurate scene understanding is crucial for safe and informed decision-making. Existing monocular solutions suffer a sharp accuracy drop beyond mid-range, with errors of 10–25% at 50–100 m. Recent deep learning–based stereo networks (e.g., FoundationStereo, DSMNet, MonSter, RAFT-Stereo, CREStereo, Selective-Stereo) achieve impressive results on benchmarks but struggle in real-world extended-range scenarios—frequently collapsing at 20–30 m and beyond, where predictions deviate by factors of 2–3x and object-level depth is often lost. In contrast, a calibrated high-quality stereo system can deliver accurate long-range estimates but at the expense of high computational overhead.
We introduce OptiRSDE (Optimized Robust Stereo Depth Estimation), a lightweight yet robust classical computer vision pipeline that integrates disparity refinement, temporal smoothing, and QR-code–based synchronization. OptiRSDE achieves <3% error at 50 m and 5–10% at 100 m, substantially outperforming both monocular methods and modern deep learning stereo baselines in real-world conditions. Operating at 5 FPS, while requiring only standard chessboard calibration and YOLO-based object detection for deployment. Temporal smoothing and outlier rejection mitigate depth jitter, producing stable long-range depth at object level. Validated on DrivingStereo and a custom 1080p stereo dataset, our system demonstrates scalable, real-time, extended-range stereo depth estimation—delivering strong generalization where both monocular and state-of-the-art deep learning methods fail.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
基于标定双目、结合时序平滑与特征匹配优化的鲁棒长距离深度估计。

### 2. 核心内容
现有单目深度方案在50至100米中远距离误差达10%至25%，而主流深度学习立体网络在20至30米外预测常出现数倍偏差并丢失目标级深度。本文提出OptiRSDE，结合时序平滑与优化特征匹配，提升长距离立体深度估计的稳定性与速度。实验表明该方法在扩展测距场景下有效抑制精度崩塌，为机器人、海事与陆地自主等远距离感知提供更可靠的深度来源。

### 3. 对应检索需求
Papers central to 双目深度估计，重点关注手机双摄、小基线、校正误差和非严格校正双目。, especially work that connects or combines: dual-camera depth; rectification-free stereo; binocular depth estimation for mobile dual cameras; dual camera stereo matching small baseline; uncalibrated stereo depth estimation dual camera; mobile stereo depth estimation smartphone dual camera; stereo depth estimation for occlusion weak texture and portrait bokeh scenes; stereo depth estimation for mobile dual camera and small baseline systems; unrectified stereo matching robust to calibration and rectification errors; lightweight stereo matching for real time depth estimation on mobile devices.

### 4. 来源与原文
- Source：ICLR-2026-Public
- OpenReview：[https://openreview.net/forum?id=Z5fi5wllsw](https://openreview.net/forum?id=Z5fi5wllsw)
