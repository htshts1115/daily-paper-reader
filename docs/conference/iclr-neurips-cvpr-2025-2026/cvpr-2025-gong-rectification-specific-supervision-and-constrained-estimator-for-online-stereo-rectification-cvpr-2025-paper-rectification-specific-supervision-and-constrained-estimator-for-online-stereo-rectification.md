---
title: Rectification-specific Supervision and Constrained Estimator for Online Stereo Rectification
title_zh: 面向在线双目校正的校正专用监督与受约束估计器
authors: "Gong, Rui, Yap, Kim-Hui, Liu, Weide, Yang, Xulei, Cheng, Jun"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Gong_Rectification-specific_Supervision_and_Constrained_Estimator_for_Online_Stereo_Rectification_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 在线双目校正修复导致下游双目深度退化的位姿漂移
tldr: 针对振动、温度波动与机械应力造成在线双目校正漂移并严重损害下游双目深度估计的问题，本文提出面向校正任务的专用监督信号与受约束位姿估计器，使通用对应点匹配器无需真值对应点即可学习并直接优化几何约束。实验表明该方法提升了在线相对位姿与单应矩阵的估计质量，进而改善下游深度表现，为动态环境中的鲁棒立体视觉提供了更可靠的几何基础。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 动态环境中振动、温度波动和机械应力会使在线双目校正产生偏差，进而严重损害下游双目深度估计的精度。
method: 提出校正专用的监督信号，并设计受几何约束的相对位姿估计器，使通用对应点匹配器无需真值对应点即可直接优化校正约束。
result: 在动态场景数据上提高了在线相对位姿与单应矩阵的估计质量，并改善了后续双目深度估计的表现。
conclusion: 通过面向校正任务的监督与约束建模，可有效缓解校正漂移问题，为动态环境下的双目深度系统提供更可靠的几何基础。
---

## Abstract
Online stereo rectification is critical for autonomous vehicles and robots in dynamic environments, where factors such as vibration, temperature fluctuations, and mechanical stress can affect rectification accuracy and severely degrade downstream stereo depth estimation. Current dominant approaches for online stereo rectification involve estimating relative camera poses in real time to derive rectification homographies. However, they do not directly optimize for rectification constraints. Additionally, the general-purpose correspondence matchers used in these methods are not trained for rectification, while training of these matchers typically requires ground-truth correspondences which are not available in stereo rectification datasets. To address these limitations, we propose a matching-based stereo rectification framework that is directly optimized for rectification and does not require ground-truth correspondence annotations for training. We assume intrinsics are known as they are generally available on modern devices and are relatively stable. Our framework incorporates a rectification-constrained estimator and applies multi-level, rectification-specific supervision that trains the matcher network for rectification without relying on ground-truth correspondences. Additionally, we create a new rectification dataset with ground-truth optical flow annotations, eliminating bias from evaluation metrics used in prior work that relied on pretrained keypoint matching or optical flow models. Extensive experiments show that our approach outperforms both state-of-the-art matching-based and matching-free methods in vertical flow metric by 10.7% on the Carla-Flowguided dataset and 21.3% on the Semi-Truck Highway dataset, offering superior rectification accuracy.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：在线双目校正（online stereo rectification）对自动驾驶、机器人在动态环境中的双目深度估计至关重要。振动、温度波动、机械应力等会导致离线标定参数漂移，即使很小的外参误差也会显著损害下游深度估计。
- **现有方法的问题**：
  - 主流方法先实时估计相对相机位姿，再由位姿推导校正单应矩阵，但**不直接优化校正约束**，而是优化位姿或极线约束，对双目校正而言可能是次优的。
  - 所用通用对应点匹配器并非针对校正任务训练；而训练这类匹配器通常需要真值对应点，但双目校正数据集通常只有相机位姿标注，缺少真值对应点。
  - 已有评估指标常依赖预训练关键点匹配器或光流模型，在缺少真值对应点时可能引入评估偏差。
- **整体含义**：论文提出一种**基于匹配的在线双目校正框架**，直接以校正约束为目标，利用相机位姿标注生成校正专用监督信号，使半稠密匹配器无需真值对应点即可针对校正任务训练；同时构建带真值光流标注的新数据集，以更无偏地评估校正性能。

## 2. 方法论

### 2.1 核心思想

- 假设相机内参已知且相对稳定（现代设备通常可离线标定获得）。
- 整体流程：
  1. 使用半稠密匹配器（Efficient LoFTR）从左右图像提取对应点；
  2. 使用**校正约束估计器**直接求解左右校正单应矩阵 \(H_l, H_r\)；
  3. 训练阶段利用相机位姿标注构造多级、校正专用监督信号，不依赖真值对应点。

### 2.2 校正约束与误差定义

- 对对应点 \(\tilde u_l^{(i)}, \tilde u_r^{(i)}\)，校正后坐标分别为 \(H_l\tilde u_l^{(i)}\)、\(H_r\tilde u_r^{(i)}\)。
- 校正约束要求对应点校正后具有相同纵坐标，即垂直视差为零。
- 校正误差定义为校正后纵坐标之差：
  \[
  e_i=\frac{H_{l[2]}\tilde u_l^{(i)}}{H_{l[3]}\tilde u_l^{(i)}}-\frac{H_{r[2]}\tilde u_r^{(i)}}{H_{r[3]}\tilde u_r^{(i)}}
  \]
- 该误差直接量化垂直方向失配，是论文优化的核心目标。

### 2.3 多级校正专用监督

论文针对半稠密匹配器的不同阶段设计三种损失，仅需相机位姿标注：

- **校正分类损失 \(L_{cls}\)**：
  - 替换传统匹配分类损失。
  - 对每个匹配层候选对应点，利用真值校正单应计算其校正误差，若小于阈值 \(\gamma=0.5\) 则视为“正确候选”。
  - 最大化预测置信度中满足校正误差阈值候选的似然，以负对数似然形式监督中间层对应点。
- **校正误差损失 \(L_{err}\)**：
  - 对最终回归层输出的对应点，在真值校正单应下直接最小化垂直校正误差。
  - 替代传统基于匹配距离的回归损失。
- **相机位姿辅助损失 \(L_{pose}\)**：
  - 在特征提取器后接相机位姿解码器，预测相对旋转 \(R\) 和平移 \(t\)。
  - 旋转使用 6D 表示并以 L1 损失监督；平移使用余弦相似度损失监督。
  - 目的是让特征具有几何感知能力，因为即使对应点不精确但位于正确极线上，校正误差也可能为零，极线知识有助于对应点提议。
- 总损失：
  \[
  L=L_{err}+\lambda_{pose}L_{pose}+\lambda_{cls}L_{cls}
  \]
  文中经验设置 \(\lambda_{pose}=1,\lambda_{cls}=1\)。

### 2.4 校正约束估计器

- 与先估计相机位姿再分解校正单应不同，论文直接求解 \(H_l,H_r\)。
- **参数化**：
  - 已知内参 \(K_l,K_r\)，令
    \[
    H_l=KR_lK_l^{-1},\quad H_r=KR_rK_r^{-1}
    \]
  - 用欧拉角参数化旋转：
    \[
    R_l=R_X(\gamma/2)R_Y(\beta_l)R_Z(\alpha_l)
    \]
    \[
    R_r=R_X(-\gamma/2)R_Y(\beta_r)R_Z(\alpha_r)
    \]
  - 优化参数为 \(\theta=(\gamma,\beta_l,\beta_r,\alpha_l,\alpha_r)\)，共 5 自由度；绕基线旋转对校正无影响，因此约束左右相机绕基线旋转大小相等、方向相反。
- **求解**：
  - 最小化所有对应点校正误差平方和：
    \[
    \hat\theta=\arg\min_\theta \sum_i e_i^2
    \]
  - 使用 Levenberg–Marquardt 非线性最小二乘迭代求解，更新形式为
    \[
    \delta=-(J^\top J+\lambda I)^{-1}J^\top e
    \]
    其中 \(J=\partial e/\partial\theta\)。
- **鲁棒外点过滤**：
  - 使用 RANSAC，每次采样 5 个最小样本，用校正约束求解器估计参数。
  - 评分函数在 inlier 计数与校正误差之间插值：
    \[
    s(\theta,u_l,u_r)=\frac{1}{P}\sum_i \max(0,1-|e_i(\theta,u_l,u_r)|/\tau^2)
    \]
  - 固定迭代次数 \(k=16\)，阈值 \(\tau=0.75\)；最后在最高分参数对应的 inlier 上重新拟合。
- **训练数据过滤**：对含噪声相机位姿标注的数据集，先用预训练 RAFT 光流模型按平均垂直流阈值过滤样本；Semi-Truck Highway 上阈值设为 0.3。

## 3. 实验设计

### 3.1 数据集与场景

- **Carla-Flowguided**：合成数据集，具有真值相机位姿。
- **Semi-Truck Highway**：真实驾驶数据集，采集于极端振动和结构应力环境，离线标定与在线位姿偏差显著。
- **Perturbed SceneFlow**：论文自建合成数据集，基于 SceneFlow，利用深度反投影为 3D 点云，并对左右相机施加 \([-1.5,1.5]\) 度随机旋转扰动后重渲染；包含 33,196 个训练样本和 4,351 个测试样本，带真值光流标注。

### 3.2 评估指标

- **关键点偏移（Keypoint Offset）**：用 SuperPoint+SuperGlue 获取匹配关键点，计算平均垂直距离。
- **垂直光流（Vertical Flow）**：用预训练 RAFT 估计双目图像光流，计算平均垂直光流幅值。
- **下游深度估计**：使用 DLNR-Middlebury 立体匹配模型，比较基于真值校正与估计校正的深度预测，指标为 MAE 和 AbsRel。
- **相机位姿指标**：旋转误差 \(R\)、\(R_x,R_y,R_z\) 及平移方向误差 \(t\)。
- **无偏评估**：在 Perturbed SceneFlow 上使用真值光流计算垂直流指标，避免预训练关键点/光流模型偏差。

### 3.3 对比方法

- 匹配式相机位姿/校正方法：SIFT+MAGSAC、SP+SG+MAGSAC、LoFTR+MAGSAC、EfficientLoFTR+MAGSAC。
- 无匹配相机位姿方法：DirectionNet、ViTPose。
- 其他校正/位姿方法：FAR、FlowGuidedNet。
- 下游深度对比：SP+SG+MAGSAC、LoFTR+MAGSAC、EfficientLoFTR+MAGSAC、FAR、FlowGuidedNet 与本文方法。

## 4. 资源与算力

- 论文明确提到运行时测试使用**单张 NVIDIA RTX 4090 GPU 和 AMD EPYC 7302 CPU**；神经网络在 GPU 上执行，求解器在 CPU 上执行以保证公平比较。
- 训练设置：PyTorch + Kornia；Efficient LoFTR 预训练于 MegaDepth；训练 16,000 步，batch size 16；Carla-Flowguided 学习率 \(1e-4\)，Perturbed SceneFlow 和 Semi-Truck Highway 学习率 \(1e-5\)；线性学习率退火，warm-up 800 步。
- 模型规模：15.05M 参数，GPU 显存约 2937MB；推理总耗时 79ms（匹配器 41ms，求解器 38ms）。
- **未明确说明**：GPU 数量、总训练时长、能耗、训练总显存占用等算力细节未给出。

## 5. 实验数量与充分性

- 论文包含多组定量实验：
  - 主校正精度与运行时对比表（两个数据集、多种方法）；
  - 推理时间/参数量/显存分解表；
  - 下游深度估计对比表；
  - 相机位姿误差对比表；
  - 校正约束估计器消融表（5-Point vs 校正约束求解器、是否 refit）；
  - 多级监督消融表（\(L_{flow}\)、\(L_{err}\)、\(L_{err}+L_{pose}\)、\(L_{err}+L_{pose}+L_{cls}\)）；
  - Perturbed SceneFlow 无偏评估表；
  - 定性深度估计结果与数据集样本图。
- **充分性**：
  - 覆盖合成与真实数据集、校正指标、下游深度、位姿指标、运行时和消融，实验维度较完整。
  - 新数据集提供真值光流，有助于减少评估偏差。
  - 消融验证了估计器求解器、refit 以及三项监督损失各自的贡献。
- **公平性与客观性**：
  - 统一假设内参已知，评估配置尽量沿用已有工作；运行时区分 GPU 网络与 CPU 求解器。
  - 但 Semi-Truck Highway 缺少真值在线标定，深度定量仅在 Carla-Flowguided 上给出；真实数据评估仍依赖预训练关键点/光流模型。
  - 部分对比方法并非专门为校正训练，比较反映的是“通用方法 vs 校正专用方法”的差异；新数据集为合成扰动数据，与真实复杂场景仍有域差距。

## 6. 主要结论与发现

- 直接优化校正约束优于先估计相机位姿再推导校正单应；校正约束求解器配合 RANSAC 和最终 refit 对性能至关重要。
- 多级校正专用监督能够在不使用真值对应点的情况下有效训练半稠密匹配器；三项损失均带来正向贡献。
- 在 Carla-Flowguided 和 Semi-Truck Highway 上，论文方法在垂直光流指标上分别相对领先方法提升 **10.7%** 和 **21.3%**。
- 下游深度估计在 Carla-Flowguided 上优于对比方法：MAE 3.20、AbsRel 7.31，优于 FlowGuidedNet 的 4.27/12.12 等。
- 相机位姿误差也较低，说明校正精度提升的同时位姿估计作为副产物仍保持准确。
- 推理耗时 79ms，低于表中多数对比方法，兼顾精度与在线效率。
- 在带真值光流的 Perturbed SceneFlow 上，无偏评估同样显示本文方法垂直流误差最低（0.089）。

## 7. 优点

- **直接优化校正约束**：不经过“位姿估计—分解单应”的间接路径，目标与双目校正任务一致。
- **无需真值对应点训练**：利用相机位姿标注构造校正专用监督，解决校正数据集缺少对应点标注的问题。
- **多级监督设计**：分别监督特征提取、匹配层和回归层，覆盖匹配器不同阶段。
- **鲁棒估计器**：将校正误差用于 RANSAC 内点判定、评分和最终 refit，针对外点更稳健。
- **新数据集贡献**：Perturbed SceneFlow 提供真值光流，减少依赖预训练模型带来的评估偏差。
- **效率较好**：在保持较高精度的同时，推理耗时和参数量具有在线应用潜力。
- **下游验证**：不仅评估校正指标，还验证了对立体深度估计的实际改善。

## 8. 不足与局限

- **内参已知假设**：方法依赖离线标定内参且假设其稳定；若内参本身漂移或未知，适用性受限。
- **依赖相机位姿标注训练**：虽然不需要真值对应点，但仍需要位姿标注；真实数据中标注噪声需额外用 RAFT 过滤，过滤阈值可能引入偏差。
- **真实场景真值缺失**：Semi-Truck Highway 无真值在线标定，深度定量仅在 Carla-Flowguided 上给出；真实数据评估仍部分依赖预训练关键点/光流模型。
- **新数据集为合成数据**：Perturbed SceneFlow 的扰动范围有限（\([-1.5,1.5]\) 度），与真实振动、温度漂移、动态物体、滚动快门等复杂因素仍有差距。
- **极端条件覆盖有限**：对大基线、大旋转、低纹理、动态场景、严重外点比例等情况的鲁棒性未充分展开。
- **超参数固定**：RANSAC 迭代次数 \(k=16\)、阈值 \(\tau=0.75\)、LM 迭代 5 次等为经验设置，不同场景下可能需要调整。
- **算力报告不完整**：未明确 GPU 数量、总训练时长和能耗，复现成本信息有限。
- **应用限制**：方法聚焦校正单应估计，未处理图像同步、滚动快门、动态物体遮挡等在线双目系统中的其他误差源。

（完）
