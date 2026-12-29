---
title: "DEFOM-Stereo: Depth Foundation Model Based Stereo Matching"
title_zh: DEFOM-Stereo：基于深度基础模型的双目匹配
authors: "Jiang, Hualie, Lou, Zhiqiang, Ding, Laiyan, Xu, Rui, Tan, Minglang, Jiang, Wenjie, Huang, Rui"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Jiang_DEFOM-Stereo_Depth_Foundation_Model_Based_Stereo_Matching_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 8.0
evidence: 将单目深度基础模型融入双目匹配以处理遮挡与弱纹理区域
tldr: 真实场景中的遮挡与弱纹理区域会严重降低双目匹配的视差精度，为此本文提出将单目相对深度基础模型引入循环双目匹配框架。方法在特征提取阶段融合传统卷积网络与深度基础模型特征，并在迭代更新阶段注入单目深度先验，从而增强鲁棒的上下文线索。实验表明该框架在困难区域取得更准确的视差与度量深度估计，为提升双目匹配的泛化性与鲁棒性提供了新思路。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 862, \"height\": 900}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 855, \"height\": 175}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1711, \"height\": 770}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1769, \"height\": 590}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 869, \"height\": 416}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1777, \"height\": 709}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1632, \"height\": 521}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-jiang-defom-stereo-depth-foundation-model-based-stereo-matching-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1804, \"height\": 610}]"
motivation: 遮挡与弱纹理等真实场景挑战会削弱双目匹配的视差估计精度，需要引入更强的单目深度先验。
method: 构建融合卷积网络与深度基础模型DEFOM的上下文与匹配特征编码器，并在循环更新阶段注入单目相对深度线索。
result: 在遮挡和弱纹理等困难区域获得更准确的视差与度量深度估计，提升了双目匹配的鲁棒性。
conclusion: 该框架表明将单目深度基础模型与双目几何约束结合，是增强双目匹配泛化能力的有效途径。
---

## Abstract
Stereo matching is a key technique for metric depth estimation in computer vision and robotics. Real-world challenges like occlusion and non-texture hinder accurate disparity estimation from binocular matching cues. Recently, monocular relative depth estimation has shown remarkable generalization using vision foundation models. Thus, to facilitate robust stereo matching with monocular depth cues, we incorporate a robust monocular relative depth model into the recurrent stereo-matching framework, building a new framework for depth foundation model-based stereo-matching, DEFOM-Stereo. In the feature extraction stage, we construct the combined context and matching feature encoder by integrating features from conventional CNNs and DEFOM. In the update stage, we use the depth predicted by DEFOM to initialize the recurrent disparity and introduce a scale update module to refine the disparity at the correct scale. DEFOM-Stereo is verified to have much stronger zero-shot generalization compared with SOTA methods. Moreover, DEFOM-Stereo achieves top performance on the KITTI 2012, KITTI 2015, Middlebury, and ETH3D benchmarks, ranking 1^ st on many metrics. In the joint evaluation under the robust vision challenge, our model simultaneously outperforms previous models on the individual benchmarks, further demonstrating its outstanding capabilities.

---

## 论文详细总结（自动生成）

# DEFOM-Stereo 论文中文总结

## 1. 核心问题与整体含义

- **研究背景**：双目匹配是计算机视觉与机器人中获取度量深度的重要手段，但真实场景中的**遮挡、弱纹理、反光、曝光异常、模糊和高分辨率**等因素会严重削弱双目匹配线索，导致视差估计不可靠。
- **关键矛盾**：单目相对深度基础模型（如 Depth Anything V2）具有很强零样本泛化能力，能提供鲁棒的稠密深度先验；但其输出是**相对深度**，缺少度量尺度，且存在明显的**图像内尺度不一致**，尤其在合成数据（如 Scene Flow）上更严重。
- **论文目标**：将深度基础模型（DEFOM）引入循环双目匹配框架，构建 **DEFOM-Stereo**，同时利用单目深度先验的鲁棒性和双目几何约束的度量能力，提升零样本泛化与真实 benchmark 性能。
- **整体含义**：论文探索了“**深度基础模型 + 双目匹配**”的融合范式，表明单目基础模型的特征与深度先验可显著增强循环双目匹配的鲁棒性，尤其在遮挡和弱纹理区域。

## 2. 方法论

### 2.1 核心思想

- 以 **RAFT-Stereo** 为基线，将 **Depth Anything V2** 作为深度基础模型引入。
- 融合发生在两个层面：
  1. **特征层面**：用 DEFOM 的预训练 ViT/DPT 特征增强匹配特征编码器和上下文编码器。
  2. **更新层面**：用 DEFOM 预测的相对深度初始化循环视差，并设计**尺度更新模块**恢复稠密尺度，再由传统 delta update 细化局部细节。

### 2.2 组合特征与上下文编码器

- **Combined Feature Encoder**：
  - 使用 DEFOM 预训练 backbone，并初始化一个新的、可训练的共享 DPT head 预测 ViT 特征。
  - 取 DPT 最终融合特征，经卷积块对齐通道后，与 CNN 匹配特征**逐元素相加**，得到组合匹配特征。
- **Combined Context Encoder**：
  - 取 DPT 的 Reassemble 4/8/16 特征作为多尺度 ViT 上下文特征。
  - 分别经卷积块通道对齐后，与 CNN 上下文特征相加，得到 1/4、1/8、1/16 分辨率的组合上下文特征。
- 原 DEFOM 中用于深度预测的 DPT 保持固定，新初始化的 DPT head 可训练，以提供更灵活的特征。

### 2.3 相关体积与查找

- 对左右匹配特征构造全对相关体积：
  - \(C^1_{ijk}=\sum_h f^l_{hij}\cdot f^r_{hik}\)，得到 \(h\times w\times w\) 的相关体积。
- 通过沿最后一维反复 1D 平均池化构造多级相关金字塔。
- 传统 **Pyramid Lookup（PL）** 在当前视差及邻域半径内采样，搜索范围有限；论文将 PL 层级从 4 降为 2，使 delta update 聚焦局部细节。
- 提出 **Scale Lookup（SL）**：在当前视差上乘以一组预定义尺度因子，在 finest correlation volume 上采样，从而获得**全局尺度搜索能力**。

### 2.4 单目深度初始化

- 将 DEFOM 预测深度 \(z\) 转为初始视差：
  - \(d_0=\eta w \cdot \frac{z}{\max(z)}+\epsilon\)
  - 其中 \(w\) 为图像宽度，\(\eta\) 为控制比例，\(\epsilon\) 为小正偏置。
- 文中设置 \(\eta=1/2\)，\(\epsilon=0.05\)，以适配尺度更新并避免零深度问题。

### 2.5 尺度更新与 Delta Update

- **Scale Update（SU）**：
  - 在传统 delta update 之前插入 SU。
  - ConvGRU 预测稠密尺度图 \(s\)，更新方式为：
    - \(d_n=s\cdot d_{n-1}\)
  - SL 对当前视差乘以尺度因子集合 \(\{1,2,4,6,8,10,12,16\}/8\)，并采样相邻 \(\pm1\) 像素相关值，共检索 24 个相关值。
  - SU 用于恢复整体尺度一致性和稠密尺度，随后 DU 继续恢复局部细节。
- **Delta Update（DU）**：
  - 沿用 RAFT-Stereo 的多级 ConvGRU 结构，以加性残差更新视差：
    - \(d_n=d_{n-1}+\Delta d\)
  - 最细层 1/4 分辨率 ConvGRU 输入包括上下文特征、当前视差编码、相关特征和上层隐藏状态。
- **迭代设置**：训练总迭代 18 次，评估 32 次；SU 固定为 8 次。

### 2.6 损失函数

- 对多次迭代预测的视差图进行指数加权 L1 监督：
  - \(L=\sum_{n=1}^{N}\gamma^{N-n}\|d_{gt}-d_n\|_1\)，\(\gamma=0.9\)。

## 3. 实验设计

### 3.1 数据集与场景

- **预训练**：Scene Flow 合成双目数据集，200k 步，裁剪尺寸 \(320\times736\)。
- **零样本泛化评估**：在 Scene Flow 预训练后，直接测试于：
  - KITTI 2012、KITTI 2015
  - Middlebury（full、half、quarter 三种分辨率）
  - ETH3D
- **官方 benchmark 提交**：
  - KITTI 2012 / KITTI 2015：在 KITTI 2012、KITTI 2015 与 Virtual KITTI 2 混合数据上微调 50k。
  - Middlebury：两阶段微调，分别 200k 和 100k，使用 Tartan Air、CREStereo Dataset、Scene Flow、Falling Things、InStereo2k、CARLA HR-VS、Middlebury 等混合数据。
  - ETH3D：两阶段微调，300k 和 90k，使用 Tartan Air、CREStereo Dataset、Scene Flow、Sintel Stereo、InStereo2k、ETH3D 等。
  - **Robust Vision Challenge（RVC）**：使用 ViT-S 轻量 backbone，先在合成数据混合集上微调 200k，再加入真实数据微调 100k，最后 20k 强化 KITTI 2012/2015。

### 3.2 Benchmark 与指标

- KITTI 2012/2015：Bad 2.0、Bad 3.0、AvgErr、D1-bg、D1-fg、D1-all 等。
- Middlebury：Bad 2.0、AvgErr、RMS，区分 non-occluded 与 all。
- ETH3D：Bad 1.0、AvgErr、RMS，区分 non-occluded 与 all。
- RVC：在 KITTI 2015、Middlebury、ETH3D 上联合评估同一模型参数。

### 3.3 对比方法

- 对比了大量 SOTA 方法，包括：
  - DSMNet、RAFT-Stereo、DLNR、IGEV-Stereo、Selective-RAFT、Selective-IGEV、NMRF-Stereo、Mocha-Stereo、LoS、CREStereo、MC-Stereo、IGEV++、StereoBase、ViTAStereo、GANet+ADL 等。
  - RVC 对比包括 2018/2020/2022 年 RVC 冠军/亚军及 UCFNet RVC、LoS RVC 等。
- 论文还提供与 RAFT-Stereo、Selective-IGEV、Mocha-Stereo、ViTAStereo、LoS 等的定性可视化对比。

## 4. 资源与算力

- 文中明确提到使用 **PyTorch** 框架和 **NVIDIA RTX 4090 GPU**。
- 训练使用 AdamW 优化器、one-cycle 学习率调度，学习率 \(2\times10^{-4}\)，batch size 为 8。
- **未明确说明**：
  - 使用的 GPU 数量；
  - 总训练时长、总 GPU 小时或能耗；
  - ViT-L 与 ViT-S 变体的具体参数量、显存占用和推理硬件细节。
- 表 2 给出了部分方法的运行时间，DEFOM-Stereo 约为 0.30 s，但未说明具体测试硬件与输入分辨率条件。

## 5. 实验数量与充分性

- **实验组数概览**：
  - 表 1：Scene Flow 预训练后的零样本泛化，覆盖 4 个真实数据集、多个分辨率，对比约 9 个基线及 2 个 DEFOM-Stereo 变体。
  - 表 2：KITTI 2012/2015 官方 benchmark，对比约 15 个公开 SOTA 方法。
  - 表 3：Middlebury 与 ETH3D 官方 benchmark，对比约 9 个公开方法。
  - 表 4：RVC 联合评估，对比 2018/2020/2022 RVC 模型及近期 RVC 模型。
  - 图 4：多数据集零样本定性对比。
  - 消融实验：论文说明放在补充材料中，正文未展开。
- **充分性评价**：
  - 覆盖合成到真实零样本、四个主流 benchmark、RVC 联合泛化、ViT-S/ViT-L 两种 backbone，实验面较广。
  - 同时报告 non-occluded 与 all 指标，能体现遮挡区域改进。
  - 但正文缺少消融实验，无法直接验证各组件（组合编码器、深度初始化、SU、SL）的独立贡献；部分训练成本、参数量和推理效率信息不足。
- **公平性评价**：
  - 零样本实验统一使用 Scene Flow 预训练模型，具有较好可比性。
  - 官方 benchmark 微调使用目标数据集训练集，属于标准 benchmark 协议，但并非零样本场景。
  - Middlebury/ETH3D 零样本评估中，作者统计所有有效像素而非仅非遮挡区域，并说明其他方法使用其提供的 Scene Flow 预训练模型；不同方法的评估协议可能存在细节差异，需结合原文补充材料判断。
  - 排名为“写作时”的 leaderboard 排名，具有时效性。

## 6. 主要结论与发现

- DEFOM-Stereo 在 Scene Flow 预训练后表现出显著更强的零样本泛化：
  - ViT-L 变体在 KITTI 2012/2015 上达到 3.76/4.99，Middlebury full/half/quarter 为 11.95/5.91/5.65，ETH3D 为 2.35。
  - 相比 RAFT-Stereo，KITTI 误差约降低 13%，ETH3D 约降低 28%，Middlebury 降低超过一半。
  - 在 Middlebury-full 上，相比此前最佳 DLNR 误差降低超过 29%。
- 在 KITTI 2012、KITTI 2015、Middlebury、ETH3D 官方 leaderboard 上取得多项第一，尤其在遮挡和困难区域表现突出。
- 在 RVC 联合评估中，DEFOM-Stereo RVC 在 KITTI 2015、Middlebury、ETH3D 三个 benchmark 上同时优于此前 RVC 模型，Middlebury 上相对次优模型约提升 25%。
- 关键发现：DEFOM 的相对深度存在明显尺度不一致，不能直接作为精确视差使用；通过**深度初始化 + 尺度更新 + 尺度查找**，可以将其转化为有效的循环视差先验。
- 简单卷积融合 DPT 特征与 CNN 特征即可有效增强匹配和上下文编码，无需复杂 adapter。

## 7. 优点

- **方法简洁有效**：组合编码器采用卷积对齐后逐元素相加，结构简单，易于集成到 RAFT-Stereo 类框架。
- **针对性强**：明确识别 DEFOM 深度“尺度不一致”问题，并设计 SU + SL 进行稠密尺度恢复，而非简单仿射对齐。
- **全局尺度搜索**：Scale Lookup 在 finest correlation volume 上按尺度采样，突破传统金字塔查找的局部搜索范围限制。
- **初始化策略合理**：利用图像宽度归一化深度幅度，适配不同分辨率下的视差范围。
- **实验覆盖广**：零样本泛化、四个主流 benchmark、RVC 联合评估、两种 ViT backbone、定性与定量结合。
- **RVC 轻量化考虑**：RVC 模型采用 ViT-S，在联合泛化场景下仍取得领先，体现一定实用性。
- **遮挡区域改进明显**：Middlebury 上 all 指标提升大于 non-occluded，说明方法对遮挡区域尤其有效。

## 8. 不足与局限

- **计算成本较高**：依赖 ViT/DPT 深度基础模型，ViT-L 变体推理时间约 0.30 s，实时性有限；论文未报告参数量、显存和训练总成本。
- **尺度更新依赖离散尺度因子**：SL 使用固定尺度集合，对极端尺度变化或复杂场景的适应性可能受限；尺度因子和 \(\eta,\epsilon\) 为人工设定超参。
- **消融实验不在正文**：各模块贡献、编码器设计选择和 SU 迭代次数等消融放在补充材料，正文可验证性不足。
- **深度基础模型偏差风险**：方法性能受 Depth Anything V2 的域偏差和失败模式影响；在反光、透明、极端光照等场景虽有所改善，但仍可能继承单目模型的系统性误差。
- **评估协议细节**：Middlebury/ETH3D 零样本评估统计所有有效像素，与其他论文常用非遮挡协议不完全一致；官方 benchmark 微调使用目标数据集训练集，不能等同于纯零样本。
- **排名时效性**：leaderboard 排名为论文写作时状态，后续方法可能刷新。
- **应用限制**：高分辨率、大视差、实时机器人场景下，ViT-L 版本可能不适用；RVC 使用 ViT-S 是折中，但精度与效率的完整权衡未充分展开。
- **训练资源信息不完整**：未说明 GPU 数量与训练时长，复现成本难以精确估计。

（完）
