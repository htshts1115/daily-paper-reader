---
title: "MVSAnywhere: Zero-Shot Multi-View Stereo"
title_zh: MVSAnywhere：零样本多视图立体
authors: "Izquierdo, Sergio, Sayed, Mohamed, Firman, Michael, Garcia-Hernando, Guillermo, Turmukhambetov, Daniyar, Civera, Javier, Mac Aodha, Oisin, Brostow, Gabriel, Watson, Jamie"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Izquierdo_MVSAnywhere_Zero-Shot_Multi-View_Stereo_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 跨域和跨深度范围的零样本多视图立体深度估计
tldr: 现有双目与多视图立体深度方法跨室内外场景泛化差，且有效深度范围随场景变化而难以预先设定。本文提出MVSAnywhere（MVSA）通用多视图立体架构，利用Transformer并融合可变数量视图及元数据，以在未知深度范围下进行零样本深度估计。实验表明该架构能在不同域和深度范围间泛化，提升通用多视图深度估计能力。该工作为面向多样场景的立体深度模型提供了通用化设计思路。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 874, \"height\": 1165}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 740, \"height\": 378}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 872, \"height\": 305}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 849, \"height\": 528}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 857, \"height\": 262}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 873, \"height\": 234}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/fig-007.webp\", \"caption\": \"\", \"page\": 0, \"index\": 7, \"width\": 1769, \"height\": 1350}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 865, \"height\": 277}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1786, \"height\": 1240}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 700, \"height\": 214}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 860, \"height\": 284}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-izquierdo-mvsanywhere-zero-shot-multi-view-stereo-cvpr-2025-paper/table-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 858, \"height\": 387}]"
motivation: 现有多视图立体方法跨室内外域泛化差，且场景有效深度范围未知、输入视图数量可变，通用模型难以训练。
method: 提出MVSA通用多视图立体架构，采用Transformer并融合元数据与可变数量视图，以零样本方式适应不同域和深度范围。
result: 该架构可在未见域和未知深度范围下进行多视图深度估计，提升跨场景泛化能力。
conclusion: 为通用多视图立体深度估计提供了可跨域、跨深度范围的零样本方案。
---

## Abstract
Computing accurate depth from multiple views is a fundamental and longstanding challenge in computer vision.However, most existing approaches do not generalize well across different domains and scene types (e.g. indoor vs outdoor). Training a general-purpose multi-view stereo model is challenging and raises several questions, e.g. how to best make use of transformer-based architectures, how to incorporate additional metadata when there is a variable number of input views, and how to estimate the range of valid depths which can vary considerably across different scenes and is typically not known a priori? To address these issues, we introduce MVSA, a novel and versatile Multi-View Stereo architecture that aims to work Anywhere by generalizing across diverse domains and depth ranges. MVSA combines monocular and multi-view cues with an adaptive cost volume to deal with scale-related issues. We demonstrate state-of-the-art zero-shot depth estimation on the Robust Multi-View Depth Benchmark, surpassing existing multi-view stereo and monocular baselines.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：多视图立体（MVS）从多张已标定 RGB 图像估计深度，是三维重建、自动驾驶等任务的基础。现有学习型 MVS 方法通常在特定域（室内或室外）训练和测试，跨域泛化能力差。
- **核心问题**：如何训练一个“通用”MVS 模型，使其同时满足：
  1. 跨域泛化（室内、室外、航拍、桌面等）；
  2. 适应任意深度范围，且测试时深度范围通常未知；
  3. 对源视图数量和选择鲁棒；
  4. 输出 3D 一致的深度，便于网格重建。
- **整体含义**：论文提出 **MVSAnywhere（MVSA）**，目标是在零样本条件下跨域、跨深度范围进行多视图深度估计，并融合单目先验与多视图几何线索。作者称其在 Robust Multi-View Depth Benchmark（RMVDB）上取得 SOTA 零样本深度估计结果。

## 2. 方法论

### 2.1 核心思想

- 采用**代价体（cost volume）MVS 架构**，但用 Transformer 处理代价体，并引入单目 ViT 特征作为补充。
- 通过**视图数量无关、尺度无关的元数据聚合**和**自适应深度范围代价体**，解决可变视图数、未知深度范围和坐标尺度问题。
- 整体流程：参考图像与源图像 → 特征提取 → 构建代价体 → Cost Volume Patchifier → Mono/Multi Cue Combiner（ViT）→ 深度解码器 → 深度图。

### 2.2 关键组件

- **Feature Extractor**：使用 ResNet18 前两个 block，输出 \(H/4 \times W/4\) 特征。
- **Cost Volume**：将源视图特征按一组深度假设 \(D\)  warp 到参考视图，并与参考特征及几何元数据拼接。默认使用 64 个对数间隔深度 bin。
- **Reference Image Encoder**：使用 Depth Anything V2 的 ViT-B 编码器提取单目特征；输入图像 resize 到 \(14H/16 \times 14W/16\)，输出 \(H/16 \times W/16\) 特征。
- **Mono/Multi Cue Combiner**：
  - 提出 **Cost Volume Patchifier**：不是简单 stride conv 下采样代价体，而是用参考图像编码器前两个 block 的单目特征引导两次 stride convolution，将代价体 token 化为 \(H/16 \times W/16\) 序列。
  - 使用 DINOv2 初始化的 ViT-B 处理 token，并在第 2、5、9、11 个 block 注入单目特征 token，以多层级融合单目与多视图线索。
- **Depth Decoder**：基于类似 DPT 的解码器，逐步上采样并输出参考图像分辨率深度图。

### 2.3 视图数量与尺度无关的元数据

- 传统方法如 SimpleRecon 将固定数量源帧的元数据拼接后经 MLP 输出匹配分数，要求固定 8 个源视图。
- MVSA 对每个源帧单独运行 MLP，输出一个 **score** 和一个 **weight**；对 \(N\) 个源帧的权重做 softmax 后加权求和 score，作为代价体对应位置的值。因此可处理任意数量源视图。
- 为尺度无关：
  - 相对位姿元数据按所有源帧中的最大值归一化；
  - 深度假设元数据按 \(D\) 的最小/最大值归一化；
  - 网络输出通过 sigmoid 映射回代价体深度范围：
    \[
    \hat D_r = \exp\left(\log(d_{\min}) + \log(d_{\max}/d_{\min}) \cdot \sigma(x)\right)
    \]
    其中 \(x\) 为 logit，\(\sigma\) 为 sigmoid。

### 2.4 自适应深度范围

- 测试时利用已知内外参推断参考帧与各源帧之间可能匹配的最小/最大深度，在对数空间初始化深度 bin，先做一次深度预测。
- 再用初始预测的最小/最大深度重建代价体，进行第二次预测，形成**级联代价体**。
- 训练时使用已知 GT 深度范围，并对 GT 范围做随机扰动，以增强对粗略范围估计的鲁棒性。

### 2.5 训练细节

- 损失：沿用 SimpleRecon 的监督损失，包括 log 深度 L1、梯度损失和法线损失，应用于解码器四个尺度。
- 输入分辨率 \(640 \times 480\)，输出同分辨率深度图；64 个对数深度 bin。
- 训练数据为 8 个合成 MVS 数据集：Hypersim、TartanAir、BlendedMVG、MatrixCity、VKITTI2、Dynamic Replica、MVSSynth、SAIL-VOS 3D。

## 3. 实验设计

### 3.1 数据集与 Benchmark

- **训练数据**：8 个合成数据集，覆盖室内、室外、航拍、动态物体等，均提供完美 GT 深度和相机标定。
- **零样本评估**：RMVDB 的 5 个多视图数据集，均未包含在训练数据中：
  - KITTI（驾驶）
  - ScanNet（室内扫描）
  - ETH3D（建筑/室内外）
  - DTU（桌面物体）
  - Tanks and Temples（大规模场景）
- **指标**：
  - 绝对相对误差 \(\text{rel} = |\hat d - d|/d\)，越低越好；
  - 阈值内点率 \(\tau\)，阈值 1.03，越高越好。
- **额外评估**：
  - RMVDB 变体：ScanNet 使用关键帧策略，ETH3D 使用去畸变图像和 GT；
  - ScanNet Mesh Evaluation：评估 3D 一致性、Chamfer 距离、Precision/Recall/F-score；
  - 定性比较和动态物体、低重叠场景分析。

### 3.2 对比方法

- 无位姿方法：DeMoN、DeepV2D、MAST3R raw output。
- 有位姿且提供每图像深度范围：MVSNet、Vis-MVSNet、PatchmatchNet、MVSFormer++ 多个变体。
- 单目方法：Depth Pro、Metric3D、UniDepthV1/V2、Depth Anything V2。
- 有位姿但无每图像范围：Fast-MVSNet、MVS2D、Robust MVD Baseline、MAST3R + 作者三角化扩展。
- MVSA 属于“有位姿、无每图像深度范围”组，直接预测 metric depth。

## 4. 资源与算力

- 论文**未明确说明**使用的 GPU 型号、数量、训练时长或总计算量。
- 仅在致谢中提到感谢计算基础设施支持，并列出部分项目资助信息。
- 因此无法从论文正文判断具体算力规模；这一点属于信息缺失。

## 5. 实验数量与充分性

- **主实验**：在 RMVDB 的 5 个数据集上对比约 20 余种方法/变体，覆盖单目、MVS、无位姿、有位姿、提供/不提供深度范围等多种设置。
- **消融实验**：表 4 包含 9 组消融（A–I），分别考察：
  - ViT Small；
  - SimpleRecon 架构；
  - 去掉 GT 范围噪声；
  - 去掉 DAV2 预训练权重；
  - 固定深度 bin；
  - 去掉 Mono/Multi Cue Combiner ViT；
  - 去掉 bin refinement；
  - 朴素 patchification。
- **其他实验**：
  - RMVDB 变体实验；
  - ScanNet Mesh Evaluation；
  - 定性比较；
  - 补充材料中的位姿尺度鲁棒性实验。
- **充分性评价**：
  - 实验覆盖较广，主表、消融、网格重建和变体 benchmark 相互支撑，整体较充分。
  - 公平性方面，作者按输入信息分组，并标注部分 baseline 是否在评估数据集上训练过；但部分 baseline 的训练数据与评估集存在重叠，需结合括号标注理解。
  - 消融实验在较低分辨率且不使用元数据下进行，与完整模型存在设置差异，结论需谨慎外推。
  - 未报告多次运行的方差或置信区间，统计显著性信息有限。

## 6. 主要结论与发现

- MVSA 在 RMVDB 零样本深度估计上取得 SOTA：平均 rel 2.7、\(\tau\) 77.0，优于 MAST3R 三角化版本（3.4 / 70.1）和 Robust MVD Baseline（6.3 / 56.0）等。
- 在 KITTI、ScanNet、ETH3D、DTU、Tanks and Temples 上均表现较强，尤其在 DTU 和 Tanks and Temples 上优势明显。
- 在 RMVDB 变体中进一步提升：ScanNet rel 3.22 / \(\tau\) 69.45，ETH3D rel 1.27 / \(\tau\) 93.24。
- 在 ScanNet Mesh Evaluation 中，MVSA 未在 ScanNet 训练，但 Chamfer 5.66、F-score 0.652，优于部分在 ScanNet 上训练的方法，说明其 3D 一致性较好。
- 消融表明：ViT 规模、DAV2 预训练、自适应 bin refinement、Cost Volume Patchifier、Mono/Multi Cue Combiner 和 GT 范围扰动均对性能有贡献。
- 定性结果显示 MVSA 在低重叠区域和动态物体上比传统 MVS 更鲁棒，深度边缘更清晰且尺度更一致。

## 7. 优点

- **通用性设计明确**：同时针对跨域、跨深度范围、可变视图数和 3D 一致性四个目标，系统性强。
- **视图数量无关的元数据聚合**：每源帧独立预测 score/weight 后加权，避免固定源帧数限制，工程上实用。
- **尺度无关处理**：对相对位姿和深度假设做归一化，并用 sigmoid 映射回深度范围，增强对非度量坐标系的适应性。
- **自适应代价体**：测试时利用几何推断深度范围并级联细化，不依赖预设固定深度范围。
- **单目与多视图融合充分**：Cost Volume Patchifier 和 ViT 多层级注入单目特征，兼顾几何匹配与单目先验。
- **零样本结果强**：在多个未见数据集上超过多种 MVS 和单目 baseline，且网格重建质量较好。
- **消融较完整**：对关键模块和训练策略均有针对性验证。

## 8. 不足与局限

- **依赖已知相机内外参和位姿**：论文明确指出方法仍需要已知 intrinsics 和 poses，未解决无位姿或位姿不准确场景。
- **未显式建模时序一致性**：虽然使用多视图信息，但不强制或鼓励时间一致性，视频序列应用可能受限。
- **训练数据全为合成数据**：虽然多样，但与真实场景仍可能存在域差距；真实动态场景评估有限。
- **动态物体处理未专门建模**：定性上优于传统 MVS，但方法本身没有显式动态物体分割或运动建模。
- **深度范围推断依赖几何与初始预测**：在极端视角、低重叠或错误位姿下，初始范围估计可能失败；级联细化增加测试开销。
- **算力与训练成本未披露**：无法评估可复现性和计算门槛。
- **实验统计信息有限**：未报告多次运行方差、失败案例或不确定性估计。
- **部分对比公平性需注意**：部分 baseline 在评估数据集上训练过，虽然作者用括号标注，但跨方法比较仍需结合训练数据差异理解。
- **消融设置与完整模型不完全一致**：低分辨率、无元数据，可能低估或改变某些模块的实际贡献。

（完）
