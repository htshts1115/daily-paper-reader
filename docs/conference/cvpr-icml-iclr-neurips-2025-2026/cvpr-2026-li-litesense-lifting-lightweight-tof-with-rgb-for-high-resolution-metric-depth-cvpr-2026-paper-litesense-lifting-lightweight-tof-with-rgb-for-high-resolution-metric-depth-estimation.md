---
title: "LiteSense: Lifting Lightweight ToF with RGB for High-Resolution Metric Depth Estimation"
title_zh: LiteSense：以RGB提升轻量飞行时间传感器实现高分辨率度量深度
authors: "Li, Yusheng, Lou, Lizhi, Tang, Yan, Miao, Zekai, Zhang, Shaoming, Wang, Jianmei"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Li_LiteSense_Lifting_Lightweight_ToF_with_RGB_for_High-Resolution_Metric_Depth_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 轻量RGB-ToF融合面向资源受限高分辨率度量深度，非立体匹配
tldr: 针对度量深度估计难以在资源受限设备上兼顾绝对尺度、高分辨率和泛化性的问题，论文提出轻量RGB-ToF融合框架LiteSense。方法利用紧凑归一化直方图信号与RGB线索，通过U-Net式编码解码器形成RGB-D输入并恢复高分辨率深度。该框架面向低成本传感器和轻量部署。其轻量化思路与移动端深度需求相关，但依赖ToF而非双摄立体匹配。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 资源受限部署需要兼顾度量精度、高分辨率和轻量化的深度方案。
method: 融合RGB与紧凑归一化直方图ToF信号并采用U-Net式编解码。
result: 在轻量框架下实现高效可靠的高分辨率度量深度估计。
conclusion: 对移动端轻量深度有参考价值，但非双目立体匹配。
---

## Abstract
Metric depth estimation aims to recover depth maps with absolute scale, high resolution, and cross-scene consistency from visual observations. Existing approaches either rely on large-scale models or costly sensors to preserve metric accuracy and generalization, both ill-suited to resource-constrained deployment. In this paper, we propose LiteSense, a lightweight RGB-ToF fusion framework that leverages compact normalized histogram (CNH) signals together with RGB cues to achieve efficient and reliable metric depth estimation. Specifically, LiteSense leverages a U-Net-style encoder-decoder that forms an RGB-D input by concatenating RGB with upsampled ToF depth, providing explicit metric priors. To address resolution disparity and recover fine details, we introduce the **Patch-wise CNH Spatial Injection (PCSI)** module, which leverages zone-wise histogram measurements via cross-attention to guide high-level feature fusion. Extensively evaluated on NYUv2 and SUN RGB-D, LiteSense consistently outperforms monocular baselines and DELTAR with substantially lower computational cost, and demonstrates promising zero-shot generalization. We further introduce THDR3K, the first indoor RGB-ToF-CNH dataset, where LiteSense achieves real-world accuracy comparable to--and in challenging cases surpassing--Intel RealSense. All the relevant source codes and the collected dataset are available at GitHub.

---

## 论文详细总结（自动生成）

# LiteSense 论文结构化总结

## 1. 核心问题与整体含义

- **研究背景**：度量深度估计（Metric Depth Estimation）要求从视觉观测中恢复具有**绝对尺度、高空间分辨率、跨场景一致性**的深度图，是自动驾驶、机器人导航、VR/AR 等 3D 感知任务的基础。
- **现有矛盾**：
  - 主动传感（LiDAR、结构光、ToF）可提供物理可靠的度量深度，但通常昂贵、笨重；
  - 单目深度估计灵活、分辨率高，但缺乏绝对尺度先验，跨场景度量精度不稳定；
  - 大规模单目模型（如 Depth Anything、Metric3D、ZoeDepth）精度高但参数量和计算量大，难以部署到资源受限设备；
  - 轻量 ToF 传感器（如 VL53L8CH）成本低、可输出度量先验，但空间分辨率极低（如 8×8），无法独立重建稠密几何。
- **核心问题**：如何在**轻量模型 + 低成本传感器**条件下，兼顾度量精度、高分辨率细节和跨场景泛化能力。
- **整体含义**：论文提出 **LiteSense**，一种轻量 RGB-ToF 融合框架，利用 ToF 传感器输出的**紧凑归一化直方图（CNH）**信号与 RGB 图像互补，实现高效、可靠的高分辨率度量深度估计；并构建首个室内 RGB-ToF-CNH 数据集 **THDR3K**，面向边缘设备部署。

## 2. 方法论

### 2.1 核心思想

- 采用 **U-Net 风格编码器-解码器**，将低分辨率 ToF 深度上采样后与 RGB 拼接为 RGB-D 输入，提供显式度量尺度先验；
- 将 ToF 的 CNH 分布信息独立编码，并通过 **Patch-wise CNH Spatial Injection（PCSI）** 模块在局部空间块内以跨注意力注入高层 RGB-D 特征；
- 在保持轻量的同时，利用 CNH 的区域级深度分布统计恢复细节、抑制跨区域干扰。

### 2.2 关键技术细节

- **ToF 辅助信息利用**：
  - 不同于 DELTAR 用均值和方差近似单高斯分布并固定采样，LiteSense 直接使用传感器固件输出的 CNH；
  - ToF 深度图与 CNH 分开表示：深度图作为 RGB-D 输入通道提供初始尺度先验，CNH 独立编码后注入高层特征。
- **混合特征提取**：
  - **Spatial Block**：基于 MobileNetV4 Small 的四个下采样块，调整通道宽度和步幅，输出 1/2、1/4、1/8、1/16 多尺度 RGB-D 特征；
  - **Histogram Block**：每个 ToF 区域独立归一化 CNH，每区域为 18 bin 的一维分布，共 64 个独立分布；采用无下采样的 MLP 编码器保留分布结构。
- **PCSI 模块**：
  - 将 RGB-D 特征图 \(F \in \mathbb{R}^{H\times W\times C_I}\) 与 CNH 嵌入 \(H \in \mathbb{R}^{N^2\times C_H}\) 均匀划分为 \(N\times N\) 个不重叠空间块；
  - 每个 RGB-D 块 \(F_i\) 与对应 CNH 特征 \(H_i\) 配对，经 \(1\times1\) 卷积统一维度；
  - 以 RGB-D 特征为 Query、CNH 特征为 Key/Value 做**局部跨注意力**，得到增强块 \(\tilde F_i=\phi(F_i,H_i)\)；
  - 所有块结果拼接回原布局后送入解码器；
  - 仅在 **1/2 和 1/4 尺度**注入 CNH：一方面保证每个 patch 有足够空间样本与 CNH 交互，另一方面避免多尺度重复分块造成块边界伪影。
- **深度解码器**：U-Net 式渐进上采样，逐步融合语义与空间细节，输出全分辨率度量深度图。
- **损失函数**：
  - 总损失 \(L = L_{\text{SILog}} + L_{\text{Grad}}\)；
  - SILog 使用尺度不变对数损失，残差 \(g_i=\log(d_i)-\log(d_{gt,i})\)，参数 \(\lambda=0.85,\ \alpha=10\)；
  - Gradient MAE 约束深度梯度与真值梯度的一致性，保留边界细节。

## 3. 实验设计

### 3.1 数据集与场景

- **NYUv2**：按已有工作选取 24K 子集用于训练和域内评估；输入分辨率 416×416。
- **SUN RGB-D**：2860 个样本，用于**零样本泛化**评估（NYUv2 训练后直接测试）。
- **THDR3K**：论文自建首个室内 RGB-ToF-CNH 数据集：
  - 硬件：Intel RealSense D435i 提供 RGB 和稠密深度真值，STM VL53L8CH 提供低分辨率 ToF 深度和 CNH；
  - 经联合标定获得空间对齐的 RGB、稠密深度、低分辨率 ToF 深度和 CNH；
  - 共 **2738 对样本**，来自 **16 个室内场景、31 个房间**；
  - CNH 为 18 bin，覆盖 0–5.4 m，有效工作范围约 4.0 m，每 bin 约 0.3 m。
- **模拟 ToF 数据**：在 NYUv2/SUN RGB-D 上按 FOV 配置划分空间区域，计算每区域深度分布，取分布峰值作为 ToF 深度，并将深度样本离散化为 bin 形成 CNH。

### 3.2 Benchmark 与指标

- 指标：\(\delta_1,\delta_2,\delta_3\) 阈值精度、RMSE、AbsRel；
- 效率指标：参数量（M）、FLOPs（G），统一在 416×416 输入下报告；
- 应用评估：部署推理时延；平面墙场景下的 bias 和 jitter；与 RealSense 的定性深度图对比。

### 3.3 对比方法

- **单目度量深度估计**：AdaBins、UniDepth、ZoeDepth、Metric3D-V2-L、DA-V2-L、DA-V2-S、HybridDepth；
- **辅助引导度量深度估计**：PriorDA-S、DELTAR；
- 同时标注了各方法的预训练数据规模和微调数据规模，以区分训练数据量差异。

## 4. 资源与算力

- 训练使用**单张 NVIDIA RTX 3090 GPU**；
- 输入分辨率 416×416，batch size 32，训练 50 epochs；
- 优化器 AdamW，初始学习率 0.001，权重衰减 0.01，warm-up + cosine annealing；
- 未使用预训练权重（without pretrained）；
- **论文未明确报告总训练时长、GPU 小时数或能耗**；
- 部署测试平台：NVIDIA RTX-3060 GPU、Intel i5-12400F CPU、Rockchip RK3576 NPU；480×480 输入下分别约 15 ms、160 ms、570 ms（未量化）。

## 5. 实验数量与充分性

- **主要定量实验**：
  - 表 1：NYUv2 域内对比，覆盖 7 个单目方法和 2 个辅助引导方法；
  - 表 2：SUN RGB-D 零样本对比，6 个方法；
  - 表 3：THDR3K 真实/模拟输入对比，6 个方法 + LiteSense 两种设置；
  - 表 4：NYUv2 消融实验，7 组变体，分别考察 ToF 深度特征、深度通道、采样分布、CNH、PCSI 等组件。
- **定性与应用实验**：
  - 图 6：NYUv2 多方法定性深度图与等深线对比；
  - 图 7：与 RealSense 的 bias/jitter 定量对比及真实室内深度图定性对比；
  - 多硬件平台部署时延测试。
- **充分性评价**：
  - 覆盖域内、零样本、真实传感器、消融、部署和传感器质量对比，整体较完整；
  - 消融实验清晰验证了 CNH 和 PCSI 的贡献；
  - 但 THDR3K 规模较小（2738 样本），真实数据实验仅一个数据集；
  - 部分对比的公平性存在限制：PriorDA-S 等通用先验方法未必针对低分辨率 ToF/CNH 输入适配；DELTAR 在 THDR3K 上仍依赖模拟输入；模拟 CNH 与真实 CNH 存在明显差异，LiteSense-Real 需微调后才能用于真实数据；
  - 零样本评估仅限 SUN RGB-D，未覆盖室外、动态或更多传感器类型。

## 6. 主要结论与发现

- 在 NYUv2 上，LiteSense 仅 **5.48 M 参数、33.87 G FLOPs**，取得 \(\delta_1=0.982\)、AbsRel=0.029、RMSE=0.197 m；
  - 相比 DELTAR（\(\delta_1=0.952\)、AbsRel=0.064、18.55 M 参数），精度明显提升且参数量减少约 70%；
  - 与 SOTA 单目方法 HybridDepth 相比仍有小差距（\(\delta_1\) 差约 8% 以内，AbsRel 差约 12% 以内），但计算成本显著更低。
- 在 SUN RGB-D 零样本评估中，LiteSense 取得最佳结果：\(\delta_1=0.980\)、RMSE=0.228 m、AbsRel=0.032，优于 DELTAR 和单目方法，显示较强跨场景泛化能力。
- 在 THDR3K 上：
  - 模拟输入设置下 \(\delta_1=0.959\)、AbsRel=0.054；
  - 真实数据微调后 \(\delta_1=0.914\)、RMSE=0.538 m、AbsRel=0.091，整体优于对比方法；
  - 真实场景深度质量与 Intel RealSense 可比，在低纹理和遮挡区域更完整稳定，部分挑战场景可超越 RealSense。
- 消融表明：**CNH 原生分布显著优于仅深度输入或高斯采样分布**；PCSI 局部跨注意力优于全局跨注意力；RGB-D 通道拼接是有效利用 ToF 空间先验的方式。
- 部署方面，LiteSense 在 GPU/CPU/NPU 上均具备实时或近实时能力，验证了边缘部署可行性。

## 7. 优点

- **轻量高效**：5.48 M 参数、33.87 G FLOPs，显著低于 DELTAR 和主流单目度量模型，适合资源受限设备。
- **首次引入 CNH**：将轻量 ToF 的归一化直方图信号用于深度估计，保留区域深度分布信息，而非仅用均值/方差近似。
- **PCSI 设计合理**：利用 CNH 与 ToF 区域块状对齐的特性，做局部跨注意力融合，避免全局注意力带来的跨区域干扰；仅在 1/2 和 1/4 尺度注入，兼顾 patch 样本量与伪影抑制。
- **数据集贡献**：构建首个室内 RGB-ToF-CNH 数据集 THDR3K，填补真实轻量 ToF 直方图数据空白。
- **实验链条完整**：涵盖域内、零样本、真实传感器、消融、部署时延和与 RealSense 的 bias/jitter 对比。
- **真实场景验证**：不仅依赖模拟 ToF，还在真实硬件上验证了融合策略的有效性，并展示低纹理/遮挡区域相对双目深度相机的优势。

## 8. 不足与局限

- **传感器有效范围限制**：ToF 有效范围约 4 m，超过 3.5 m 后精度下降；场景超出 ToF 范围时主要依赖 RGB 结构线索，度量可靠性可能降低。
- **数据集规模与多样性有限**：THDR3K 仅 2738 样本、16 场景、31 房间，且使用单一 ToF 传感器和 RealSense 真值；真值本身存在传感器误差，可能影响评估客观性。
- **模拟与真实域差异**：模拟 CNH 与真实 CNH 分布差异明显，真实部署需微调；论文未系统分析模拟到真实的域适应机制。
- **实验覆盖不足**：仅室内静态场景，未涉及室外、动态物体、透明/反光/强光等挑战；零样本仅 SUN RGB-D；未与更多最新大规模度量深度模型进行全面对比。
- **公平性限制**：部分辅助引导基线未针对低分辨率 ToF/CNH 输入专门适配；DELTAR 在 THDR3K 上使用模拟输入，比较条件不完全对等。
- **细节与边界**：定性结果显示极小物体边界可能略弱；CNH 18 bin、0.3 m 间隔的量化较粗，可能限制精细深度分布表达。
- **部署与工程信息不完整**：未报告训练总时长、能耗、量化后精度；NPU 推理 570 ms 未量化，实际边缘部署的实时性仍需进一步优化。
- **方法泛化性**：PCSI 的 patch 划分与 8×8 ToF 区域绑定，若更换传感器分辨率/FOV，需要重新设计分块与对齐策略。

（完）
