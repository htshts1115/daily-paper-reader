---
title: "ARES: Unifying Asymmetric RGB-Event Stereo for Probabilistic Scene Flow Estimation"
title_zh: ARES：统一非对称RGB-事件双目用于概率场景流估计
authors: "Lee, Jie Long, Lee, Gim Hee"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_ARES_Unifying_Asymmetric_RGB-Event_Stereo_for_Probabilistic_Scene_Flow_Estimation_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 非对称彩色与事件双目中的视差和跨视角对应估计
tldr: 针对高速动态场景中运动模糊和传统相机时间分辨率不足的问题，该方法将事件相机与彩色相机组成非对称双目，并利用多模态上下文注意力在跨视角约束下融合时空信息。框架在同一对应空间中联合估计视差与光流，从而实现概率场景流估计。实验表明这种混合模态双目设定能提升高速动态场景的稠密运动估计，为异构双目视觉提供可复用的融合范式。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 针对高速动态场景中运动模糊、光照变化和传统相机时间分辨率不足的问题，探索彩色与事件相机的非对称双目融合。
method: 提出ARES框架，利用多模态上下文注意力在跨视角约束下融合彩色与事件特征，并在统一对应空间中联合估计视差与光流。
result: 在非对称彩色与事件双目设定下实现稠密概率场景流估计，提升高速动态场景的运动与深度感知。
conclusion: 表明异构双目融合可缓解传统相机在高速场景下的感知瓶颈，为事件双目视觉提供通用框架。
---

## Abstract
Estimating dense three dimensional motion in dynamic high speed scenes remains challenging due to motion blur, illumination variation, and the limited temporal resolution of conventional cameras. We introduce ARES, a unified framework for Asymmetric RGB-Event Stereo that addresses these issues through a hybrid setup where an event camera captures fine grained temporal dynamics and an RGB camera provides rich spatial structure. To integrate these heterogeneous modalities, we propose Multimodal Contextual Attention, a transformer based fusion mechanism that attends to spatial and temporal contexts under cross view constraints and forms a unified correspondence space for disparity and optical flow estimation. Building on this shared representation, we introduce Temporal Disparity Posterior Fusion, a probabilistic framework that models the evolution of disparity posteriors to infer disparity change and recover metrically coherent scene flow. Trained with sparse supervision and dense self consistency cues, our ARES achieves geometrically consistent and temporally stable three dimensional motion estimation across diverse driving scenarios. Experiments show that ARES attains state of the art performance in scene flow estimation among RGB-event stereo methods, establishing a principled path toward unified asymmetric multimodal stereo sensing. Code available at the project website.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：动态高速场景中的稠密三维运动估计（场景流）同时依赖**空间几何（视差/深度）**与**时间运动（光流）**，但传统 RGB 双目在高速运动、运动模糊和光照剧变下时间分辨率不足；事件相机时间分辨率高、动态范围大，却只响应亮度变化，空间结构稀疏。
- **核心问题**：如何统一**非对称 RGB–事件双目**中的异构模态，在跨视角、跨时间条件下联合估计视差、光流与场景流，并保持几何一致性与时间稳定性。
- **整体含义**：论文提出 **ARES** 框架，将 RGB 作为空间锚点、事件流作为时间运动线索，通过多模态注意力与概率化视差后验融合，实现稠密、度量一致的三维运动估计。其主张不是单纯在静态深度上超越 RGB 双目或在瞬时运动上超越事件双目，而是追求**几何–时间联合一致性**。

## 2. 方法论

### 2.1 问题形式化

- 输入为左右视角 \(v\in\{L,R\}\) 在 \(t_0,t_1\) 的 RGB 帧 \(I_t^v\) 与事件体素网格 \(E_t^v\)。
- 联合预测左视角前向光流 \(\hat f^L=(u^L,v^L)\)、\(t_0/t_1\) 视差 \(d_{t_0}^L,d_{t_1}^L\)，以及左参考像素空间场景流：
  \[
  s^L=(u^L,v^L,u^R)
  \]
- 通过光流将 \(t_1\) 视差反向 warp 到 \(t_0\)，定义视差变化 \(\Delta d=d_{t_0}^L-\tilde d_{t_1}^L\)，并令 \(u^R=u^L-\Delta d\)，从而保证左右视角几何一致。

### 2.2 跨模态桥接表示

- 基于亮度恒常性，事件积分与相邻 RGB 帧对数强度差近似等价：
  \[
  B_i=\log I(\tau_{i+1})-\log I(\tau_i)\approx c\int_{\tau_i}^{\tau_{i+1}}e(t)dt
  \]
- RGB 域用**时间图像差分**表示 \(B_i\)，事件域用**积分事件计数**表示 \(B_i\)，形成时间对齐的共享桥接模态，作为跨视角锚点。

### 2.3 多模态上下文注意力 MCA

- 使用三个模态专用编码器：
  - RGB 编码器：ConvNeXt + DINOv3 主干 + 轻量残差 CNN 适配器，提取空间语义；
  - 事件编码器：循环 CNN + FPN，处理体素化事件，提取多尺度时间运动特征；
  - 桥接编码器：轻量 CNN，编码桥接图像的结构线索。
- 将左右视角桥接特征投影到共享 Q/K/V 空间，投影权重跨视角共享，形成视角无关的对应空间。
- 采用**交错式自注意力与交叉注意力**：先自注意力，再以 RGB 特征做交叉注意力，再自注意力，再以事件特征做交叉注意力；使 RGB 空间结构与事件时间动态交替细化同一查询表示。
- 使用 Axial RoPE 编码水平/垂直位置，提升空间对齐与分辨率泛化。
- MCA 输出统一特征 \(\{F_{t_0}^L,F_{t_0}^R,F_{t_1}^L,F_{t_1}^R\}\)，同时服务光流跨时间匹配与视差跨视角匹配。

### 2.4 时间视差后验融合 TDPF

- 视差相关体积经 softmax 形成每个像素的离散视差后验分布。
- 用估计光流将 \(t_1\) 的视差及其后验反向 warp 到 \(t_0\)，并沿视差轴插值到固定 \(K\) 个 bin，得到分辨率不变的后验。
- 将对齐后的视差、视差差、两个时刻后验及 MCA 特征拼接为 \(Z\)，由紧凑 2D CNN 预测视差变化残差：
  \[
  \Delta \hat D=(\tilde D_{t_1\to0}-D_{t_0})+\Delta \hat D_{\text{res}}
  \]
- 最终由 \(u^R=u^L-\Delta\hat D\) 得到场景流，显式建模视差演化及其不确定性。

### 2.5 训练目标

- 总损失：
  \[
  \mathcal L=\lambda_f\mathcal L_f+\lambda_d\mathcal L_d+\lambda_p\mathcal L_p+\lambda_w\mathcal L_w
  \]
- \(\mathcal L_f,\mathcal L_d\)：有效像素上的 masked \(\ell_1\) 光流/视差监督；
- \(\mathcal L_p\)：RGB 前向 warp 光度一致性，结合 SSIM 与 \(\ell_1\)，\(\alpha=0.85\)；
- \(\mathcal L_w\)：时间视差 warp 损失，用 softmax splatting 前向 warp \(\hat D_{t_0}+\Delta\hat D\)，与 \(t_1\) 真值视差比较。
- 训练采用**稀疏监督 + 稠密自监督/自一致性线索**，场景流真值仅用于评估。

## 3. 实验设计

- **数据集**：
  - **DSEC**：640×480，Prophesee Gen3 事件传感器 + 全局快门 RGB，LiDAR 派生 20 Hz 光流与视差真值。作者未用官方验证集，而是从训练集划出 4 个序列（zurich_city_04_a/b、interlaken_01_a/b）作为评估子集，其余训练。
  - **MVSEC**：346×260，DAVIS346，室内外驾驶场景；按先前工作训练于 outdoor_day2，评估于 outdoor_day1。
- **评价指标**：端点误差 EPE，以及误差超过 1 px / 5 px 的像素比例。
- **对比方法**：
  - EMatch：事件双目联合光流与视差；
  - RAFT-3D：RGB 稠密 SE(3) 场景流；
  - ZEST：零样本非对称事件–RGB 视差，仅参与视差比较；
  - ARES-Base：仅桥接表示、无 MCA/TDPF 的简化版。
- **公平性设置**：所有基线在相同训练划分上重训；EMatch 与 ARES-Base 不直接输出场景流，按式 (5) 由连续视差和光流推导场景流。
- **实验组数**：
  - 两个数据集上的主定量对比（表 1、表 2）；
  - DSEC 上的消融实验（表 3），包括 w/o MCA、w/o TDPF、w/o SSL、No DINOv3、ARES-CA、ARES-RGB、ARES-Event；
  - 两个数据集上的定性结果（图 3）。

## 4. 资源与算力

- 论文正文**未明确说明** GPU 型号、数量、训练时长、显存占用或推理速度。
- 仅能确认使用了 ConvNeXt/DINOv3、循环 CNN+FPN、Transformer 注意力与相关体积等模块；具体训练算力不可从文中获知。

## 5. 实验数量与充分性

- **数量**：2 个数据集主实验 + 1 组较完整消融 + 定性对比，规模中等。
- **充分性**：
  - 消融覆盖 MCA、TDPF、自监督损失、DINOv3 主干、纯交叉注意力、单模态 RGB/Event，能支撑核心组件有效性；
  - 但消融仅在 DSEC 上进行，未在 MVSEC 重复；
  - 未报告参数量、FLOPs、推理延迟、显存等效率指标；
  - 未做跨数据集泛化、不同事件阈值/噪声、时间错位、标定漂移等鲁棒性实验。
- **客观性与公平性**：
  - 基线在同一训练划分重训，较公平；
  - 但 ZEST 仅比较视差，场景流比较不完整；
  - EMatch/ARES-Base 的场景流由公式推导，与直接预测场景流的方法存在任务设定差异；
  - DSEC 使用自建评估子集而非官方验证集，虽因场景流真值限制有合理性，但会降低与既有文献的直接可比性；
  - MVSEC 误差数值受 10 cm 基线与 DSEC 60 cm 基线差异影响，作者也承认像素单位误差不可直接跨数据集比较。

## 6. 主要结论与发现

- ARES 在 **RGB–事件双目场景流**方法中取得领先：
  - DSEC 场景流 EPE **4.608**，>5 px 比例 **0.300**；
  - MVSEC 场景流 EPE **0.752**，>1 px 比例 **0.240**。
- 单任务上并非全面最优：
  - DSEC 光流 EPE 0.485，略逊于 EMatch 的 0.452；
  - DSEC 视差 EPE 0.502，略逊于 RAFT-3D 的 0.486；
  - MVSEC 视差 EPE 0.110 为最佳，光流 0.815 仍逊于 EMatch 的 0.774。
- 消融表明：
  - 去掉 MCA 后视差/光流/场景流均显著退化；
  - 去掉 TDPF 后场景流 EPE 从 4.608 升至 6.340，说明概率视差演化建模对场景流最关键；
  - 去掉自监督损失、仅用交叉注意力、单模态 RGB/Event 均变差，支持非对称融合与交错注意力的必要性；
  - 去掉 DINOv3 仅小幅下降，说明性能主要来自框架设计而非主干。
- 定性结果显示 ARES 在高速、运动模糊和光照变化下保持更连贯的场景流与更稳定的深度演化。

## 7. 优点

- **问题定位清晰**：抓住 RGB 空间强、事件时间强这一互补性，提出非对称双目统一框架。
- **桥接表示有物理依据**：用对数强度差与事件积分建立跨模态时间对齐，而非简单拼接。
- **MCA 设计较合理**：共享 Q/K/V 投影实现视角无关融合，交错自/交叉注意力避免模态顺序主导，Axial RoPE 增强空间对齐。
- **TDPF 具有概率建模特色**：显式融合视差后验与不确定性，而非仅回归视差差，提升场景流时间一致性。
- **监督策略务实**：稀疏真值 + 光度一致性 + 时间视差 warp，自监督与几何约束结合。
- **消融较有针对性**：覆盖核心模块、注意力形式、主干和单模态，结论较清楚。
- **代码开源**，有利于复现。

## 8. 不足与局限

- **监督稀疏与数据偏差**：依赖 DSEC 稀疏 LiDAR 真值，纹理缺失或低光区域可能过拟合；场景流真值只能从训练分区生成，评估子集为自建，存在与官方 benchmark 不完全一致的风险。
- **桥接假设较强**：假设近同步传感与亮度恒常性，对时间错位、标定漂移、事件噪声和对比度阈值变化敏感。
- **TDPF 物理约束不足**：未显式 enforce 刚体运动或长程一致性，动态物体边界和遮挡区域可能仍不稳定。
- **实验覆盖有限**：仅两个驾驶数据集，缺少室内、机器人、手持、高速非驾驶等场景；未报告跨数据集泛化。
- **对比基线有限**：未与更多近期 RGB–事件场景流/非对称双目方法比较；ZEST 仅比视差；部分基线场景流为推导结果。
- **效率与部署信息缺失**：无 GPU 型号、训练时长、参数量、推理速度、能耗等，难以评估实际部署成本。
- **指标解释需谨慎**：像素单位 EPE 受双目基线和分辨率影响，跨数据集数值不可直接比较；未报告深度/度量空间误差。
- **消融仅限 DSEC**，且未系统分析失败案例、遮挡、低纹理、极端光照等条件。

（完）
