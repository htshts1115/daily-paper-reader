---
title: "PromptStereo: Zero-Shot Stereo Matching via Structure and Motion Prompts"
title_zh: PromptStereo：通过结构与运动提示的零样本立体匹配
authors: "Wang, Xianqi, Yang, Hao, Wang, Hangtian, Cheng, Junda, Xu, Gangwei, Lin, Min, Yang, Xin"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_PromptStereo_Zero-Shot_Stereo_Matching_via_Structure_and_Motion_Prompts_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 6.0
evidence: 利用单目深度提示与迭代精化的零样本立体匹配
tldr: 针对现有立体匹配方法在零样本泛化中偏重代价体构建和视差初始化、迭代精化阶段利用单目深度先验不足的问题，论文提出PromptStereo。该方法设计基于单目深度基础模型解码器的提示循环单元，将结构与运动提示融入迭代精化，以增强零样本立体匹配的泛化能力。其核心贡献在于改进迭代精化模块对深度先验的表示与利用，为通用立体深度估计提供更强泛化手段。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有立体匹配方法在零样本泛化中偏重代价体构建和视差初始化，迭代精化阶段利用深度先验不足。
method: 提出基于单目深度基础模型解码器的提示循环单元，将结构与运动提示融入迭代精化。
result: 增强迭代精化对单目深度先验的表示与利用，提升零样本立体匹配泛化能力。
conclusion: 为通用立体深度估计提供更强的零样本泛化手段。
---

## Abstract
Modern stereo matching methods have leveraged monocular depth foundation models to achieve superior zero-shot generalization performance. However, most existing methods primarily focus on extracting robust features for cost volume construction or disparity initialization. At the same time, the iterative refinement stage, which is also crucial for zero-shot generalization, remains underexplored. Some methods treat monocular depth priors as guidance for iteration, but conventional GRU-based architectures struggle to exploit them due to the limited representation capacity. In this paper, we propose Prompt Recurrent Unit (PRU), a novel iterative refinement module based on the decoder of monocular depth foundation models. By integrating monocular structure and stereo motion cues as prompts into the decoder, PRU enriches the latent representations of monocular depth foundation models with absolute stereo-scale information while preserving their inherent monocular depth priors. Experiments demonstrate that our PromptStereo achieves state-of-the-art zero-shot generalization performance across multiple datasets, while maintaining comparable or faster inference speed. Our findings highlight prompt-guided iterative refinement as a promising direction for zero-shot stereo matching.

---

## 论文详细总结（自动生成）

# PromptStereo 论文结构化总结

## 1. 核心问题与整体含义

- **研究背景**：立体匹配旨在从一对校正后的图像中估计稠密逐像素视差，为三维场景理解提供关键深度信息，广泛应用于自动驾驶等任务。近年来，借助单目深度基础模型（如 Depth Anything V2、DPT）提升零样本泛化能力成为主流方向。
- **核心问题**：现有方法主要把精力放在**代价体构建**与**视差初始化**（特征提取、鲁棒代价体、初始视差），而**迭代精化阶段**对零样本泛化同样关键，却研究不足。
- **具体瓶颈**：少数方法尝试用单目深度先验指导迭代，但主流基于 GRU 的循环单元存在三重局限：
  1. GRU 独立于视觉基础模型，需从零训练，无法继承强先验；
  2. 隐藏状态被限制在狭窄范围，难以处理极端视差变化或复杂几何结构；
  3. 通过直接卷积融合输入与隐藏状态，既扭曲原始状态又压缩外部输入，导致指导含义不明确。
- **整体含义**：论文提出以单目深度基础模型的解码器构建新型循环单元，把单目结构线索与立体运动线索以"提示"形式注入迭代精化，实现更强表示能力与可扩展性的零样本立体匹配。

## 2. 方法论

### 2.1 整体框架（PromptStereo）

- 以 **MonSter** 为基线，沿用其特征提取与代价体构建流程，核心创新在迭代精化模块（用 PRU 替换 GRU）与初始视差融合（AIF）。
- 流程：左右图 → 特征编码 → 代价体构建与聚合 → 初始视差 + 单目相对深度 → **Affine-Invariant Fusion** → **Prompt Recurrent Unit** 迭代精化 → 最终视差。

### 2.2 特征提取与代价体

- 单目分支：冻结的 **Depth Anything V2** 输出相对深度 $d_M$ 与深度特征 $F_M$（保持单目先验，训练时不更新）。
- 立体分支：MonSter 的特征编码器（预训练 Depth Anything V2 + 特征迁移网络）输出多级立体特征 $F_L^i, F_R^i$；冻结 DINOv2 编码器，其余可训练。
- 代价体：沿用 MonSter/IGEV-Stereo 策略，构建 group-wise correlation volume $V_G$、3D 聚合得到 geometry encoding volume $V_E$、全对相关体 $V_A$，池化为多级金字塔，统称 $V_C$。

### 2.3 Affine-Invariant Fusion（AIF）

- **动机**：代价体初始视差缺乏全局几何一致性（受视差范围限制）；单目相对深度结构先验强但存在尺度与平移的仿射歧义。
- **做法**：
  1. 用中位数 $t(d)$ 与平均绝对偏差 $s(d)$ 对视差做仿射不变归一化：$\hat d = (d - t(d)) / s(d)$；
  2. 将归一化后的单目深度投影回视差空间：$d'_M = s(d_0)\hat d_M + t(d_0)$；
  3. 用 $d_0$ warp 右特征，与左特征拼接，经卷积 + Sigmoid 得到置信度图 $c$；
  4. 融合：$d_F = c \odot d_0 + (1-c) \odot d'_M$，作为迭代精化起点。
- **说明**：对齐不一定完美，但后续迭代精化可纠正残差。

### 2.4 Prompt Recurrent Unit（PRU）

- **核心思想**：观察到单目深度基础模型（如 DPT）解码器本身具有多分辨率精化结构，与"由粗到细"的多级 GRU 迭代架构相似；因此直接采用 DPT 解码器的精化层作为统一的多级循环单元，并以预训练权重初始化，从而自然继承单目深度先验。
- **状态初始化**：用 $d_0$ warp 右特征后与左特征拼接，经卷积生成各分辨率初始隐藏状态 $h_0^i$（相比传统仅用左特征，更早学习立体对应）。
- **Structure Prompt（SP）**：归一化当前视差 $\hat d_k$，与归一化相对深度求差 $D = |\hat d_k - \hat d_M|$，捕捉仿射不变几何差异；经结构编码器编码后，以**残差加法**形式注入隐藏状态 $h = h + \text{ConvBlock}(P_S)$，引导但不破坏继承的先验。
- **Motion Prompt（MP）**：用运动编码器编码局部代价体 $V_k$ 与当前视差 $d_k$，同样以残差加法注入 $h = h + \text{ConvBlock}(P_M^k)$，自适应整合立体运动线索。
- **更新策略**：去掉 GRU 的重置门，仅保留更新门 $z_k$；$z_k$ 由更高分辨率隐藏状态计算；多分辨率架构下提示仅在最高分辨率注入；不对隐藏状态施加范围约束，提供更灵活的表示空间；同时降低计算量、提升训练效率与推理速度。

### 2.5 损失函数

- 沿用 IGEV-Stereo：初始视差的 smooth L1 损失 + 各迭代视差的加权 L1 损失（权重 $\gamma^{K-i}$，$\gamma = 0.9$）。

## 3. 实验设计

- **数据集**：
  - 基础评估（5 个）：KITTI 2012、KITTI 2015、Middlebury V3 Training（Midd-T）、Middlebury 2021（Midd-2021）、ETH3D。
  - 高级评估（2 个，挑战场景）：DrivingStereo（4 个子集：Cloudy/Foggy/Rainy/Sunny，各 500 对）、Booster（含镜面与透明表面）。
- **指标**：EPE（逐像素绝对视差误差）与 Bad τ（误差大于 τ 像素的像素百分比），并分别报告 All / Noc（非遮挡）像素。
- **训练设置**：两种——Scene Flow（从零训练 200k 步）与 Unlimited（在 FoundationStereo、CREStereo、Falling Things、Scene Flow、Virtual KITTI 2 混合数据上从 Scene Flow 检查点续训）。
- **对比方法**：RAFT-Stereo、IGEV-Stereo、DEFOM-Stereo、MonSter（官方代码复训）、BridgeDepth、GREAT-IGEV、MGStereo、SMoE-Stereo；FoundationStereo 仅作参考（因需极大 batch 与参数，无法公平对比）；MGStereo‡ 来自官方 GitHub（在 TransScene 上微调）。
- **消融实验**：模块有效性（PRU+MP、再加 SP、再加 AIF）、模块普适性（将 RAFT-Stereo / IGEV-Stereo 的 GRU 替换为 PRU）、PRU 设计（去预训练权重、隐藏状态卷积合并、零初始化卷积）、迭代次数（4/8/12/16/32）。

## 4. 资源与算力

- 使用 **4 块 NVIDIA RTX 4090 GPU**，PyTorch 实现。
- Scene Flow 训练：batch size 8，200k 步；Unlimited 训练：从 Scene Flow 检查点续训（未明确总步数）。
- 优化器 AdamW + one-cycle 学习率调度，学习率 2e-4；crop 尺寸 384×768；训练 16 次迭代，推理 32 次迭代。
- **未明确说明**：总训练时长（小时/天）与显存占用未在文中给出，仅给出步数与 GPU 数量。

## 5. 实验数量与充分性

- **规模**：2 个 benchmark × 2 种训练设置（表 1、表 2），覆盖 7 个数据集/子集；4 组消融实验（表 3–6）；多组定性可视化（图 1、图 4、图 5）。
- **充分性**：
  - 覆盖了合成→真实、室内→室外、正常→挑战场景（透明/镜面、恶劣天气），比较全面；
  - 消融涵盖了模块贡献、普适性、初始化设计、迭代收敛性，逻辑较完整；
  - 结论"推理速度相当或更快"有专门时间记录（表 3、表 4）。
- **公平性/客观性**：
  - 所有方法使用同一测试代码；MonSter 用官方代码复训以保证公平；消融在同一组内共享相同训练配置；
  - **但需注意**：消融实验使用了缩减的数据增强、更小 crop 或更少训练迭代（作者已声明）；
  - FoundationStereo 因训练条件不可比仅作参考；MGStereo‡ 来自第三方微调结果，比较基准略有差异。

## 6. 主要结论与发现

- **SOTA 零样本泛化**：Scene Flow 训练设置下在基础 benchmark 多数指标排名第一，全部指标进入前三；相比 MonSter，Midd-2021 误差降低近 50%。
- **Unlimited 设置下更强**：Midd-2021 相比 MonSter 与 BridgeDepth 提升超 50%，甚至超过仅作参考的 FoundationStereo；Booster 上相比第二名的 MGStereo‡ 提升超 50%。
- **效率优势**：在精度提升的同时保持相当或更快的推理速度（例如 MonSter 0.64s → PromptStereo 0.36s）。
- **收敛更快**：PromptStereo 在 16 次迭代即接近最优（Midd-2021），Booster 上继续提升至 32 次迭代。
- **消融结论**：PRU+MP 已带来明显精度与速度双收益；SP 与 AIF 进一步提升性能且时间增加很小；去掉预训练权重性能下降，但随机初始化仍有竞争力，说明架构本身有效；隐藏状态与提示合并到单一卷积块会扰动信息分离，零初始化卷积反而不利收敛。

## 7. 优点

- **切入点新颖**：首次让迭代精化阶段直接继承单目深度先验，把 DPT 解码器作为循环单元，思路统一且自然。
- **提示机制设计清晰**：SP（结构差异）与 MP（运动线索）以残差加法注入，既提供指导又不破坏预训练先验，避免了传统 GRU 卷积融合的"信息扭曲与压缩"问题。
- **模块通用性强**：PRU 可作为即插即用的循环单元，在 RAFT-Stereo 与 IGEV-Stereo 上均验证了提升且推理时间几乎不变。
- **AIF 简单稳健**：基于中位数/平均绝对偏差的仿射不变归一化，无需复杂学习即可获得几何一致的初始化。
- **效率与精度兼得**：去掉重置门、条件化多分辨率操作，在提升精度的同时缩短推理时间。
- **实验覆盖面较好**：同时考察基础与高级（挑战性场景）benchmark，并报告 All / Noc 两类像素。

## 8. 不足与局限

- **作者自述局限**：极端恶劣天气场景下性能仍受限，原因有待进一步研究（DrivingStereo Foggy 等子集上 EPE 并非最优，如 1.59 vs MGStereo 1.29）。
- **依赖强基础模型**：核心性能受益于 Depth Anything V2 / DPT 预训练权重，模型规模与部署成本可能较高；论文未讨论参数量对比。
- **消融公平性折衷**：消融实验采用缩减的增强、crop 与迭代次数，与主实验配置不完全一致，可能影响结论外推。
- **对比完整性**：FoundationStereo 因训练条件不可比未纳入直接对比；MGStereo‡ 使用第三方微调结果，比较口径略有差异。
- **部分场景仍不稳定**：可视化中个别样例 Bad 2.0 仍高达 12%–32%（如 Booster/Middlebury 某些区域），说明极端几何与透明/反射表面仍是难点。
- **算力报告不完整**：未给出总训练时长、显存与参数规模，难以评估实际训练成本。
- **高级评估覆盖有限**：Unlimited 设置下 MGStereo‡ 仅在 Booster 上报告，DrivingStereo 缺少该对比项，横向比较不完整。

（完）
