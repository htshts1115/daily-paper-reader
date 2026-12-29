---
title: "OmniStereo: Real-time Omnidireactional Depth Estimation with Multiview Fisheye Cameras"
title_zh: OmniStereo：基于多视角鱼眼相机的实时全向深度估计
authors: "Deng, Jiaxi, Wang, Yushen, Meng, Haitao, Hou, Zuoxun, Chang, Yi, Chen, Gang"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Deng_OmniStereo_Real-time_Omnidireactional_Depth_Estimation_with_Multiview_Fisheye_Cameras_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 轻量级立体匹配网络实现实时深度估计
tldr: 针对全向三维感知方法计算慢、难以实时应用的问题，OmniStereo采用卡西尼投影简化光度匹配，并设计轻量级立体匹配网络以降低计算开销。该方法面向多视角鱼眼相机，在保持全向深度质量的同时实现实时推理。实验表明其能在实时条件下生成高质量全向三维信息，为机器人、无人机等应用提供更实用的深度感知方案。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 现有全向深度估计方法计算量大、难以实时运行，限制实际部署。
method: 提出OmniStereo框架，利用卡西尼投影简化光度匹配并引入轻量级立体匹配网络。
result: 实验显示该方法可在实时条件下生成高质量全向三维信息。
conclusion: 为多视角鱼眼相机的实时全向深度感知提供了高效方案。
---

## Abstract
Fast and reliable omnidirectional 3D sensing is essential to many applications such as autonomous driving, robotics and drone navigation. While many well-recognized methods have been developed to produce high-quality omnidirectional 3D information, they are too slow for real-time computation, limiting their feasibility in practical applications. Motivated by these shortcomings, we propose an efficient omnidirectional depth sensing framework, called OmniStereo, which generates high-quality 3D information in real-time. Unlike prior works, OmniStereo employs Cassini projection to simplify the photometric matching and introduces a lightweight stereo matching network to minimize computational overhead. Additionally, OmniStereo proposes a novel fusion method to handle depth discontinuities and invalid pixels complemented by a refinement module to reduce mapping-introduced errors and recover fine details. As a result, OmniStereo achieves state-of-the-art (SOTA) accuracy, surpassing the second-best method over 32% in MAE, while maintaining real-time efficiency. It operates more than 16.5xfaster than the second-best method in accuracy on TITAN RTX, achieving 12.3 FPS on embedded device Jetson AGX Orin, underscoring its suitability for real-world deployment. The code is available at https://github.com/DengJiaxi1/OmniStereo.

---

## 论文详细总结（自动生成）

# OmniStereo：基于多视角鱼眼相机的实时全向深度估计——结构化总结

## 一、核心问题与研究背景

### （一）研究动机

- **应用需求**：自动驾驶、机器人和无人机导航都需要快速可靠的全向三维感知能力，以检测并规避周围障碍物并保障运行安全。
- **现有方案的问题**：
   - LiDAR通常昂贵笨重，或只能提供稀疏三维扫描且缺少视觉外观信息。
   - 多组传统双目相机存在体积成本高以及镜头间盲区等问题。
   - **少量鱼眼相机**能显著降低系统重量和成本并覆盖更广视场角，因此成为有吸引力的替代方案；但其几何约束复杂且图像畸变严重，给全向深度估计带来挑战。
   - **基于深度学习的方法**虽然提升了精度和鲁棒性但仍存在明显瓶颈：

      - **球面扫掠类方法**依赖先验深度信息来确定候选范围在陌生环境中难以设定合适范围且受计算限制候选数量有限难以捕捉复杂场景细节导致分层不均等问题并且泛化能力不足。
      - **极线重建类方法**如CSD-Net学习复杂ERP极线不稳定MODEMODE虽用Cassini投影提高精度却忽略映射引入的误差计算量大难以实时而其他工作如某些传统后处理方案虽快但在复杂场景鲁棒性不足并且忽视跨视角融合中的深度不连续性和无效像素处理导致精度受限。

### （二）整体含义

论文提出一种兼顾**高精度与实时效率**的端到端全向深度估计框架——**OmNiStErEO**旨在解决现有全向三维感知方法计算过慢难以实际部署的问题并在多个基准上取得最先进(SOTA)精度的同时保持较高
