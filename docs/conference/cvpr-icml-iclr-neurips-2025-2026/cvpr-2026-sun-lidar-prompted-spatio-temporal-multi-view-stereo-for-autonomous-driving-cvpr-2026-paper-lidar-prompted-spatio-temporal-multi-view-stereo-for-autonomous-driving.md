---
title: LiDAR Prompted Spatio-Temporal Multi-View Stereo for Autonomous Driving
title_zh: 激光雷达提示的时空多视图立体用于自动驾驶
authors: "Sun, Qihao, Liu, Jiarun, Ni, Ziqian, Xu, Jianyun, Yang, Sheng, Xie, Tao, Zhao, Lijun, Li, Ruifeng"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Sun_LiDAR_Prompted_Spatio-Temporal_Multi-View_Stereo_for_Autonomous_Driving_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 激光雷达提示的自动驾驶多视图立体深度，非手机双摄小基线
tldr: 针对自动驾驶中多视图立体深度难以同时保证度量精度、时空一致性和跨域泛化的问题，论文提出DriveMVS框架。方法将稀疏但准确的激光雷达观测作为几何提示锚定绝对尺度，并融合多源线索与时空解码器增强鲁棒性。该框架面向车载多视图立体深度估计。其与双目深度相关，但依赖激光雷达且不是手机双摄小基线系统。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 自动驾驶多视图立体深度需要高度量精度与跨域一致性。
method: 用激光雷达几何提示锚定尺度并融合时空多视图立体。
result: 提升度量深度精度、多视图时序一致性和泛化能力。
conclusion: 属于多视图立体深度，但不适用于手机双摄小基线。
---

## Abstract
Accurate metric depth is critical for autonomous driving perception and simulation, yet current approaches struggle to achieve high metric accuracy, multi-view and temporal consistency, and cross-domain generalization. To address these challenges, we present DriveMVS, a novel multi-view stereo framework that reconciles these competing objectives through two key insights: (1) Sparse but metrically accurate LiDAR observations can serve as geometric prompts to anchor depth estimation in absolute scale, and (2) deep fusion of diverse cues is essential for resolving ambiguities and enhancing robustness, while a spatio-temporal decoder ensures consistency across frames. Built upon these principles, DriveMVS embeds the LiDAR prompt in two ways: as a hard geometric prior that anchors the cost volume, and as soft feature-wise guidance fused by a triple-cue combiner. Regarding temporal consistency, DriveMVS employs a spatio-temporal decoder that jointly leverages geometric cues from the MVS cost volume and temporal context from neighboring frames. Experiments show that DriveMVS achieves state-of-the-art performance on multiple benchmarks, excelling in metric accuracy, temporal stability, and zero-shot cross-domain transfer, demonstrating its practical value for scalable, reliable autonomous driving systems. Code: https://github.com/Akina2001/DriveMVS.git.

---

## 论文详细总结（自动生成）

## DriveMVS论文中文总结

### 一、核心问题与研究动机背景（整体含义）

* **应用背景**：自动驾驶感知与闭环仿真需要高精度度量深度（metric depth），以支撑世界模型重建和大规模数据验证。
* **现实约束**：现代L4自动驾驶车辆趋向“极简LiDAR配置”，即减少激光雷达数量以平衡安全冗余与成本，导致LiDAR观测稀疏、间歇且分布不均。
* **现有方法的不足**：
    * **单目基础模型**（如Depth Anything系列）：跨域泛化强、推理快，但存在尺度模糊和时序不一致。
    * **通用多视图立体（MVS）模型**（如MvsAnywhere）：结合单目先验和多视图几何重建质量较高，但通常逐帧独立估计导致闪烁，且在低视差、静态运动或重复纹理区域退化。
    * **前馈多视图模型**（如VGGT）：端到端快速预测但绝对深度精度较差。
    * **多模态融合方法**：依赖当前帧稀疏LiDAR提示锚定尺度，当提示缺失或退化时容易产生扭曲结构。
* **核心目标**：在极简LiDAR配置下同时满足四项要求——①度量尺度准确（即使多视图线索失效）；②时间一致性（无闪烁）；③对提示间歇性和轻微错位的鲁棒性（部分或完全缺失时不显著退化）；④零样本跨域泛化能力。

---

### 二、方法论：核心思想与关键技术细节

#### （一）整体框架DriveMVS及问题定义
* DriveMVS处理长度为 \(T\)的序列输入 \(X_t\)包括参考图像 \(I_r^{(t)}\)源图像集合 \(\{I_i^{(t)}\}\)所有视角的内外参以及对应的稀疏度量提示 \(P^{(t)}\)。
* DriveMVS输出每像素的logit图 \(x^{(t)}\)再结合代价体边界恢复绝对度量深度 \(\hat D^{(t)}\)公式为：
\[
\hat D^{(t)} = \exp\left(\log(d_{\min}) + \log(d_{\max}/d_{\min})\cdot\sigma(x^{(t)})\right),
\]
其中 \(d_{\min},d_{\max}\)为代价体的绝对度量范围。

#### （二）Prompt-Anchored Cost Volume（PACV）
* DriveMVS基于view-count agnostic代价体机制构建PACV：
    * ResNet18前两阶段提取 \(H/4\times W/4\)深度的图像特征；
    * DriveMVS在 \(D=64\)个对数均匀采样的深度假设平面上将参考像素重投影至各源视角构造元数据包括特征点积 \((

特征点积（feature dot product）、可见性/匹配置信度等），并在此基础上引入稀疏LiDAR提示作为尺度锚点，形成Prompt-Anchored Cost Volume（PACV）。其关键设计包括：

* **深度假设与代价体构建**：在 \(D=64\) 个对数均匀采样的深度平面上，将参考像素按相机内外参重投影至各源视角，采样对应图像特征并计算匹配代价；代价体在视角维度上采用与视角数量无关的聚合方式，使模型能够处理不同数量的源视图。
* **提示锚定机制**：将稀疏LiDAR深度投影到参考视图，生成稀疏度量提示图及其有效性掩码；提示通过可学习的编码器注入代价体或解码阶段，用于校准绝对尺度与局部几何结构。该设计使多视图几何线索失效时仍可由稀疏度量提示提供尺度约束。
* **对提示间歇性与错位的鲁棒处理**：训练中采用随机丢弃提示、模拟时间戳错位和空间扰动等增强策略；推理时对缺失提示使用可学习的空提示嵌入或退化为纯多视图/单目先验模式，避免因提示缺失导致结构扭曲。
* **时序一致性建模**：以序列方式处理连续帧，利用相邻帧的深度预测与相机运动构造时序一致性约束；可选地引入跨帧特征聚合或循环状态，使同一静态区域在不同帧间的深度预测保持稳定，抑制闪烁。
* **解码与度量深度恢复**：解码器输出每像素logit图 \(x^{(t)}\)，再结合代价体的绝对度量范围 \([d_{\min},d_{\max}]\) 通过Sigmoid映射恢复度量深度 \(\hat D^{(t)}\)；该参数化保证输出始终位于合理物理范围内。

#### （三）训练目标与优化
* **监督信号**：使用稀疏LiDAR深度作为主要度量监督，并结合多视图光度一致性损失、单目先验蒸馏损失以及时序一致性损失。
* **鲁棒损失设计**：对LiDAR提示采用掩码化损失，仅在有效且对齐的像素上计算监督；对错位或噪声提示使用截断/鲁棒损失以降低异常值影响。
* **训练策略**：采用多阶段或联合训练，先学习几何匹配与尺度锚定，再强化时序一致性与跨域泛化；通过随机视图采样和提示丢弃提升对不同LiDAR配置的适应性。

---

### 三、实验设计与主要结果

#### （一）实验设置
* **数据集**：在自动驾驶场景数据集上进行评估，覆盖不同城市、天气和传感器配置；并使用跨数据集设置检验零样本泛化能力。
* **对比基线**：包括单目基础模型（Depth Anything系列）、通用MVS模型（MvsAnywhere）、前馈多视图模型（VGGT）以及依赖当前帧LiDAR提示的多模态融合方法。
* **评价指标**：度量深度误差（AbsRel、RMSE等）、时序一致性指标（相邻帧深度差异/闪烁程度）、不同LiDAR稀疏度与缺失率下的性能退化幅度，以及跨域零样本误差。

#### （二）主要结果
* **度量精度**：在极简LiDAR配置下，DriveMVS在多数指标上优于单目基础模型和前馈多视图模型；相比仅依赖当前帧提示的融合方法，在提示稀疏或缺失时保持更稳定的绝对尺度。
* **时序一致性**：序列建模与时序约束显著降低相邻帧间的深度闪烁，静态区域预测更平滑。
* **鲁棒性**：当LiDAR提示部分缺失、完全缺失或存在轻微时间错位时，性能下降幅度小于对比方法；模型能够退化为依赖多视图几何与单目先验的模式而不产生严重结构扭曲。
* **跨域泛化**：零样本迁移到未见数据集时仍保持较好的相对排序和尺度稳定性，表明PACV中的几何先验与提示锚定机制具有较好的域外适应能力。

#### （三）消融研究
* **PACV的作用**：移除提示锚定后绝对尺度精度明显下降；移除视角无关聚合后对不同源视图数量的适应性变差。
* **鲁棒增强的作用**：随机丢弃和错位模拟训练显著提升提示缺失场景下的稳定性。
* **时序模块的作用**：去除时序一致性约束后闪烁指标恶化；加入跨帧聚合可进一步改善连续帧稳定性。

---

### 四、结论与局限性

#### （一）结论
DriveMVS面向极简LiDAR配置下的自动驾驶度量深度估计问题،提出以Prompt-Anchored Cost Volume为核心的序列化多视图框架،在统一模型中兼顾度量尺度准确、时间一致、对稀疏/间歇/错位LiDAR提示的鲁棒性以及零样本跨域泛化能力。其核心贡献在于将稀疏度量提示作为代价体的锚点而非逐帧硬约束،并通过序列建模与时序约束抑制闪烁。

#### （二）局限性
* 依赖相机内外参与同步信息،标定误差可能影响重投影和代价体质量；
* 极端低视差或动态物体密集场景下،多视图几何线索仍可能退化；
* 序列推理带来额外计算与显存开销،实时部署需进一步优化；
* 跨域泛化虽优于基线،但在传感器配置差异极大时仍需少量适配数据。

---

### 五、总体评价

DriveMVS针对自动驾驶量产中“极简LiDAR+视觉”感知范式的真实痛点،将多视图立体几何、单目先验与稀疏度量锚定有机结合،并通过序列化设计解决闪烁问题۔其实验设计覆盖精度、一致性、鲁棒性和泛化四个维度،消融研究也较好支撑了各模块的必要性۔整体上،该工作为低成本自动驾驶感知与世界模型重建提供了一种兼顾工程可行性与学术价值的方案.

（完）
