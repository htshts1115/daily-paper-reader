---
title: "Fast-FoundationStereo: Real-Time Zero-Shot Stereo Matching"
title_zh: Fast-FoundationStereo：实时零样本双目匹配
authors: "Wen, Bowen, Dewan, Shaurya, Birchfield, Stan"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Wen_Fast-FoundationStereo_Real-Time_Zero-Shot_Stereo_Matching_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 8.0
evidence: 实时高效双目匹配并保持零样本泛化
tldr: 现有双目基础模型虽泛化强但计算开销大，难以实时运行，而高效架构又牺牲鲁棒性且需逐域微调。本文提出Fast-FoundationStereo，通过知识蒸馏压缩混合骨干、分块神经架构搜索在时延预算下自动发现最优代价滤波设计，并结合结构化加速策略。实验表明该系列架构首次在实时帧率下实现强零样本泛化，兼顾速度与跨域鲁棒性，为实时双目深度估计提供了可行方案。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 双目基础模型泛化强但计算代价高，难以实时部署；高效架构又需昂贵的逐域微调。
method: 采用知识蒸馏压缩混合骨干、分块神经架构搜索在时延预算下优化代价滤波设计，并结合结构化加速。
result: 该系列架构首次在实时帧率下实现强零样本泛化，兼顾速度与跨域鲁棒性。
conclusion: 为实时双目匹配提供了不牺牲泛化能力的高效架构方案。
---

## Abstract
Stereo foundation models achieve strong zero-shotgeneralization but remain computationally prohibitive forreal-time applications. Efficient stereo architectures, on the other hand, sacrificerobustness for speed and require costly per-domain fine-tuning.To bridge this gap, we present Fast-FoundationStereo, a family of architectures that achieve, for the first time, strong zero-shot generalization at real-time frame rate. We employ a divide-and-conquer acceleration strategy with three components: (1) knowledge distillation to compress the hybrid backbone into a single efficient student; (2) blockwise neural architecture search for automatically discovering optimal cost filtering designs under latency budgets, reducing search complexity exponentially; and (3) structured pruning for eliminating redundancy in the iterative refinement module. Furthermore, we introduce an automatic pseudo-labeling pipeline used to curate 1.4M in-the-wild stereo pairs to supplement synthetic training data and facilitate knowledge distillation. The resulting model can run over 10x faster than FoundationStereo while closely matching its zero-shot accuracy, thus establishing a new state-of-the-art among real-time methods. Project page: https://nvlabs.github.io/Fast-FoundationStereo

---

## 论文详细总结（自动生成）

# Fast-FoundationStereo 论文总结

## 1. 核心问题与整体含义

- **研究动机**：双目立体匹配在机器人、AR/VR、自动驾驶等场景中需要高精度深度估计，但实际部署通常受严格时延约束。
- **领域矛盾**：
  - 以 FoundationStereo、MonSter、StereoAnywhere 等为代表的**双目基础模型**具有强零样本泛化能力，但依赖重型混合骨干、Disparity Transformer、迭代细化等模块，计算开销大，难以实时运行。
  - 以 LightStereo、RT-IGEV、BANet 等为代表的**实时双目方法**速度快，但通常牺牲模型容量和鲁棒性，且依赖逐域微调，难以直接用于开放环境。
- **论文目标**：提出 **Fast-FoundationStereo**，在保持强零样本泛化的同时实现实时推理，填补“基础模型泛化性”与“实时效率”之间的空白。
- **整体含义**：论文不是从零设计一个轻量网络，而是对 FoundationStereo 的三个计算瓶颈——特征提取、代价滤波、视差细化——分别采用蒸馏、分块神经架构搜索和结构化剪枝进行系统加速，并辅以大规模真实图像伪标签数据。

## 2. 方法论

### 2.1 总体框架

- 基于 **FoundationStereo** 的三阶段流程：
  1. 特征提取；
  2. 代价体构建与代价滤波；
  3. 基于 ConvGRU 的迭代视差细化。
- 采用“**分而治之**”加速策略，对三个阶段分别设计压缩/搜索/剪枝方案，最终可组合出不同速度—精度权衡的模型族。

### 2.2 混合单目与双目先验蒸馏

- FoundationStereo 的特征骨干由 **DepthAnythingV2** 与 **Side-Tuning CNN** 组成，分别提供单目先验和双目适配特征，但计算开销大。
- 论文将二者冻结为教师，蒸馏到一个**单一高效学生骨干**：
  - 教师输出多尺度特征金字塔；
  - 学生通过 MSE 损失匹配教师多级特征；
  - 通道不匹配时加入线性投影层；
  - 训练时每个 batch 同时包含左右图像，以保留双目统计相似性。
- 训练多个不同容量的学生骨干，形成不同速度—精度档位。
- 选择蒸馏而非剪枝的原因：剪枝仍需保留双模块且受 ViT 瓶颈限制，精度下降后难以在互联网规模数据上恢复。

### 2.3 代价滤波的分块神经架构搜索

- 代价体由 group-wise correlation 与 concatenation volume 构成，FoundationStereo 使用 3D hourglass + Disparity Transformer 双分支进行代价滤波。
- 直接剪枝代价滤波模块收益有限，因为代价体通道数本身较小；直接蒸馏又需要人工设计候选结构。
- 论文将代价滤波网络划分为若干操作块：
  - 3D 卷积层；
  - 3D 反卷积层；
  - Axial-Planar Convolution；
  - 残差 3D 卷积；
  - 特征引导代价体激励；
  - 整个 Disparity Transformer 作为一个块，变化 FFN 维度、头数和层数。
- **分块候选构建**：每个块保持输入/输出通道一致，且运行时间不超过教师对应块。
- **分块蒸馏与评估**：
  - 每个学生块独立训练，以教师对应块输出为目标，使用 L2 损失；
  - 最后预测初始视差的块使用 smooth L1 对真值监督；
  - 教师冻结；
  - 将候选块替换回教师模型，端到端测量误差变化 \(\Delta m_i\) 和时延变化 \(\Delta t_i\)。
- **组合搜索**：用整数线性规划求解：
  \[
  \min \sum_{i=1}^{N}(\Delta m_i)^\top e_i,\quad
  \text{s.t.}\ \sum_{i=1}^{N}(\Delta t_i)^\top e_i \le \Delta\tau
  \]
  其中 \(e_i\) 为候选块 one-hot 选择向量，\(\Delta\tau\) 为相对教师的时延预算。
- 该策略将搜索训练复杂度从 \(O(n^N)\) 降至 \(O(n)\)，并可通过不同 \(\Delta\tau\) 得到模型族。

### 2.4 细化模块的结构化剪枝

- ConvGRU 细化模块存在循环依赖：每轮输入 \(d_{k-1}, h_{k-1}\)，输出 \(d_k, h_k\)。
- 论文先构建**循环依赖图**，除常规相邻层依赖外，加入三条约束：
  1. 预测视差和 convex upsampling mask 的最终层输出通道固定；
  2. 消费 \(h_{k-1}\) 的层输入通道与输出 \(h_k\) 的层输出通道联合剪枝；
  3. motion encoder 消费索引体积特征的输入通道固定。
- 使用一阶 Taylor 展开评估参数重要性，全局排序后剪除最不重要的 \(\alpha\) 比例参数。
- 剪枝后冻结教师其余部分，端到端重训练细化模块，损失为：
  \[
  \mathcal{L}=\sum_{k=1}^{K}\gamma^{K-k}\|d_k-d\|_1+
  \lambda\sum_{i=1}^{L}\|x_i-x_i'\|_2^2
  \]
  其中 \(\gamma=0.9\)，\(\lambda=0.1\)，第二项为逐层特征蒸馏。
- 实验显示细化模块冗余较大，激进剪枝后可通过重训练恢复精度。

### 2.5 真实图像自动伪标签流程

- 使用 Stereo4D 的互联网双目视频，时间采样步长为 10，得到约 **1.4M** 双目图像对。
- 流程：
  1. 教师 FoundationStereo 预测左图视差；
  2. 单目深度估计器预测深度；
  3. 二者通过相机参数反投影并计算法向图；
  4. 计算逐像素法向余弦相似度，阈值化得到一致性掩码；
  5. 用开放词汇分割检测天空区域，排除天空后计算一致性，天空视差置零；
  6. 一致性不足的样本丢弃，剩余视差作为伪标签。
- 该法向一致性检查比直接在深度/视差空间比较更适应开放场景的深度范围变化和噪声。
- 伪标签数据用于学生模型最终训练，属于输出空间蒸馏，与特征蒸馏互补。

## 3. 实验设计

### 3.1 数据集与场景

- **Middlebury-H / Middlebury-Q**：室内高精度双目数据，用于零样本泛化和运行时评测。
- **ETH3D**：室内外灰度双目数据。
- **KITTI 2012 / KITTI 2015**：真实驾驶场景，稀疏 LiDAR 真值。
- **Booster-Q**：包含大量透明、镜面等非朗伯表面的鲁棒性评测。
- 训练数据：FoundationStereo 使用的混合数据集，加上论文生成的 1.4M 真实图像伪标签数据。
- 评估均为**零样本**：目标数据集未参与训练。

### 3.2 指标与 benchmark

- **BP-X**：视差误差大于 X 像素的像素比例。
- **D1**：KITTI 常用指标，误差大于 3 像素且大于真值视差 5% 的像素比例。
- **EPE**：Booster 上的平均端点误差。
- 运行时在 **NVIDIA 3090 GPU** 上测量，主要在 Middlebury-Q 分辨率下比较；部分模型给出 TensorRT 加速时间。

### 3.3 对比方法

- 强泛化/基础模型类：StereoAnywhere、DEFOM-Stereo、MonSter、Zero-RAFT-Stereo、FoundationStereo。
- 实时/高效类：IINet、LightStereo-L、RT-IGEV、BANet-2D、BANet-3D。
- Booster 对比还包括 RAFT-Stereo、PSMNet、GMStereo、PCVNet、DLNR、Selective-IGEV、IGEV、NMRF 等。
- 对部分实时方法，论文用与自身相同的训练数据（含伪标签）重新训练，以增强公平性；带 \(*\) 的方法仅用 SceneFlow 训练。

## 4. 资源与算力

- 论文明确提到的硬件：
  - 推理与运行时评测使用 **NVIDIA 3090 GPU**；
  - 部分结果使用 **TensorRT** 加速。
- 训练配置：
  - 使用 8 次细化迭代；
  - 代价体最大视差设为 192；
  - 评估时不限制视差范围。
- **未明确说明**：
  - 训练使用的 GPU 数量；
  - 总训练时长或 GPU 小时；
  - 各阶段蒸馏、NAS 候选训练、剪枝重训练的具体算力开销；
  - 伪标签生成的总计算成本。
- 因此，论文在推理效率上报告充分，但训练成本与可复现算力信息不完整。

## 5. 实验数量与充分性

- 主要实验组包括：
  - 表 1：Middlebury-H/Q、ETH3D、KITTI 2012/2015 上的零样本定量对比，覆盖十余种方法；
  - 表 2：Booster-Q 非朗伯表面鲁棒性对比；
  - 表 3：特征骨干蒸馏策略消融（无蒸馏、余弦相似度、MSE）；
  - 图 8：代价滤波分块搜索与随机候选在多个时延预算下的对比；
  - 图 9：细化模块剪枝比例对精度和速度的影响；
  - 表 4：伪标签数据对 RT-IGEV、LightStereo-L 和本文方法的消融；
  - 图 10：运行时分解；
  - 图 1、4、7：定性结果与蒸馏效果可视化。
- **充分性评价**：
  - 覆盖多个公开数据集、多个指标、实时与非实时方法、非朗伯场景和多个消融，整体较充分。
  - 对实时竞争方法使用相同训练数据重训，并在同一硬件测速，公平性较好。
  - 但仍有局限：随机候选对比每个预算仅采样 10 个模型；未报告多次运行的方差或置信区间；部分 Booster 数字引用自其他论文；训练算力未披露；缺少对极端分辨率、大视差、边缘设备部署的系统评测。

## 6. 主要结论与发现

- Fast-FoundationStereo 在实时方法中取得显著领先的零样本泛化性能，并在多个数据集上接近甚至部分超过计算昂贵的泛化模型。
- 相比 FoundationStereo，运行速度提升 **10 倍以上**，零样本精度仅有 modest 下降：
  - Middlebury-Q BP-2：2.12 vs 1.30；
  - ETH3D BP-1：1.22 vs 0.50；
  - KITTI 2012 D1：2.35 vs 2.30；
  - KITTI 2015 D1：3.25 vs 2.80。
- 运行时：本文方法在 Middlebury-Q 上约 **49 ms**，TensorRT 下约 **21 ms**；FoundationStereo 约 **496 ms**，MonSter 约 **336 ms**。
- 在 Booster-Q 非朗伯表面上，本文方法明显优于 RT-IGEV 等实时方法，但仍落后于 FoundationStereo。
- 蒸馏混合单目与双目先验能提升零样本泛化，尤其改善透明/半透明等困难区域。
- 分块 NAS 在相同延迟预算下稳定优于随机组合候选，说明代理目标有效。
- 细化模块存在较大冗余，结构化剪枝后重训练可恢复大部分精度。
- 伪标签数据对本文方法和 RT-IGEV、LightStereo-L 均有稳定提升，对仅用 SceneFlow 训练的方法提升更明显。

## 7. 优点

- **问题定位清晰**：准确抓住基础双目模型“泛化强但慢”、实时模型“快但泛化弱”的核心矛盾。
- **分而治之的加速框架**：针对特征提取、代价滤波、视差细化分别采用蒸馏、NAS、剪枝，方法针对性强。
- **分块 NAS 设计巧妙**：将指数级组合搜索拆成块级蒸馏与 ILP 组合，显著降低搜索复杂度，并支持时延预算约束。
- **剪枝考虑循环依赖**：针对 ConvGRU 的循环结构设计依赖图和联合剪枝约束，比通用剪枝更贴合立体匹配模块。
- **伪标签流程有针对性**：用法向一致性而非直接深度/视差比较，并显式处理天空区域，适应开放场景。
- **实验较扎实**：多数据集、多指标、多方法对比，包含蒸馏、NAS、剪枝、伪标签和运行时分解等消融。
- **工程部署意识强**：提供不同速度—精度档位，并报告 TensorRT 加速结果，贴近实际部署需求。

## 8. 不足与局限

- **依赖教师模型上限**：学生模型蒸馏自 FoundationStereo，其零样本能力受教师质量和覆盖范围限制；教师偏差可能被继承。
- **伪标签质量风险**：伪标签依赖教师视差、单目深度、相机参数和开放词汇分割；在遮挡、反射、透明、动态物体或相机参数不准时可能产生系统性错误。
- **实时性仍依赖硬件**：49 ms 约 20 FPS、TensorRT 21 ms 约 47 FPS 是在 NVIDIA 3090 上测得，尚未验证边缘设备或低功耗平台；论文将量化列为未来工作。
- **大视差与高分辨率限制**：训练时最大视差设为 192，虽然评估不限制视差范围，但对超大视差、高分辨率或极端场景的泛化仍缺少系统分析。
- **非朗伯表面仍有差距**：Booster-Q 上 BP-2 为 6.61，仍高于 FoundationStereo 的 5.18，说明透明/镜面场景的鲁棒性尚未完全追平教师。
- **训练成本未披露**：缺少 GPU 数量、训练时长、NAS 候选训练和伪标签生成的总算力，影响可复现性和成本评估。
- **实验统计性有限**：随机候选对比规模较小，未报告多次运行方差或置信区间；部分对比数字来自其他论文，实验条件可能存在细微差异。
- **应用限制**：方法面向双目立体匹配，依赖已校正双目图像和相机参数；对动态场景、极端光照、无纹理区域和实时嵌入式部署仍需进一步验证。

（完）
