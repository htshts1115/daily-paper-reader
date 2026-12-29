---
title: "Lite Any Stereo: Efficient Zero-Shot Stereo Matching"
title_zh: Lite Any Stereo：高效零样本立体匹配
authors: "Jing, Junpeng, Luo, Weixun, Mao, Ye, Mikolajczyk, Krystian"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Jing_Lite_Any_Stereo_Efficient_Zero-Shot_Stereo_Matching_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 超轻量立体深度框架，具备强零样本泛化能力
tldr: 现有立体匹配方法追求精度往往导致模型体积庞大，而高效模型通常被认为缺乏零样本泛化能力。本文提出Lite Any Stereo框架，设计紧凑骨干网络与混合代价聚合模块，并采用百万级数据的三阶段训练策略弥合仿真到真实的差距。实验表明超轻量模型仍能取得强泛化性能并在多项评测中排名第一，为移动端高效立体深度估计提供了可行方案。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有高精度立体匹配模型体积庞大，而轻量模型被认为难以具备零样本泛化能力。
method: 设计紧凑骨干网络与混合代价聚合模块，并提出百万级数据的三阶段训练策略。
result: 超轻量模型在保持高效率的同时实现强零样本泛化，并在评测中排名第一。
conclusion: 证明轻量立体匹配模型可兼顾效率与泛化，适合资源受限场景部署。
---

## Abstract
Recent advances in stereo matching have focused on accuracy, often at the cost of significantly increased model size. Traditionally, the community has regarded efficient models as incapable of zero-shot ability due to their limited capacity. In this paper, we introduce Lite Any Stereo, a stereo depth estimation framework that achieves strong zero-shot generalization while remaining highly efficient. To this end, we design a compact yet expressive backbone to ensure scalability, along with a carefully crafted hybrid cost aggregation module. We further propose a three-stage training strategy on million-scale data to effectively bridge the sim-to-real gap. Together, these components demonstrate that an ultra-light model can deliver strong generalization, ranking 1st across four widely used real-world benchmarks. Remarkably, our model attains accuracy comparable to or exceeding state-of-the-art non-prior-based accurate methods while requiring less than 1% computational cost, setting a new standard for efficient stereo matching.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究动机**：立体匹配近年追求精度，模型规模和计算量快速上升；高效模型通常被认为容量有限、缺乏零样本泛化能力，难以作为“开箱即用”的通用立体深度方案。
- **核心问题**：能否在**超轻量、低计算成本**条件下，实现强**零样本立体匹配**，并在未见真实场景中保持准确与实时性？
- **整体含义**：论文提出 **Lite Any Stereo**，主张轻量模型并非天然缺乏泛化能力；通过紧凑架构、混合代价聚合和百万级数据的三阶段训练，可在约 **33G MACs** 下取得与或优于部分非先验高精度模型相当的零样本精度，计算量不足其 **1%**。
- **定位**：面向资源受限部署的高效零样本立体匹配框架，不依赖 DepthAnything 等单目基础模型先验，以避免额外计算开销。

## 2. 方法论

### 2.1 核心思想

- 采用**紧凑骨干 + 混合 2D/3D 代价聚合 + 三阶段训练**：架构上兼顾效率与几何感知，训练上弥合合成到真实的域差距。
- 不引入单目深度基础模型先验；使用 ImageNet 预训练的 **MobileNetV2** 共享权重骨干提取多尺度特征。
- 多尺度特征（1/4、1/8、1/16、1/32）经残差上采样统一到 1/4 分辨率。

### 2.2 关键模块与流程

- **相关体构建**：对左右 1/4 特征做内积，构建视差维代价体：
  - \(C(d,h,w)=\frac{1}{N_c}\langle F_L^{1/4}(h,w),F_R^{1/4}(h,w-d)\rangle\)
  - 视差范围 \([0,D_{\max}/4]\)，\(D_{\max}=192\)。
- **混合代价聚合**：提出 \(C_{agg}=G_{2D}(G_{3D}(C))\)，即先 3D 聚合再 2D 聚合。
  - 3D 分支：多尺度 3D 卷积，显式建模视差维连续性；仅保留约 **4.8%** 的 3D 比例以控制计算。
  - 2D 分支：ConvNeXt 层进行高效空间细化。
  - 消融显示“3D→2D 串行”优于纯 2D、双边、2D→3D 和交错设计。
- **视差估计**：对聚合代价体做 soft-argmax 得到 1/4 分辨率视差，再用 convex upsampling 恢复全分辨率。
- **三阶段训练**：
  1. **Stage ① 监督训练**：在约 **1.8M** 合成标注样本上端到端训练，使用 smooth L1 视差损失，无数据增强。数据包括 SceneFlow、FallingThings、FSD、CREStereo、VKITTI2、TartanAir、Dynamic Replica。
  2. **Stage ② 自蒸馏**：教师与学生同架构，教师输入干净数据，学生输入强扰动数据；除视差损失外加入特征余弦对齐损失。消融显示**固定教师权重**优于 EMA 或硬拷贝更新。
  3. **Stage ③ 真实数据知识蒸馏**：收集约 **0.5M** 无标注真实立体图像对，用冻结的 **FoundationStereo** 生成伪标签进行微调；此阶段不再使用自蒸馏。数据包括 Flickr1024、InStereo2k、Holopix50K、DrivingStereo、SouthKenSV、UASOL 等。

## 3. 实验设计

- **评测数据集/场景**：
  - **KITTI 2012 / KITTI 2015**：户外驾驶，LiDAR 真值，报告 D1、EPE。
  - **ETH3D**：室内外灰度立体对，激光扫描真值，报告 Bad 1.0、EPE。
  - **Middlebury**：室内高精度真值，主表报告半分辨率、非遮挡设置下的 Bad 2.0、EPE。
  - **DrivingStereo weather**：雨天、晴天、雾天、多云四类天气，各 500 帧，报告 D1、EPE。
  - **KITTI 在线 leaderboard**：测试集结果，用于域内/榜单比较。
- **指标**：EPE、Bad-X、D1；同时报告 MACs（KITTI 分辨率 1242×375）和推理时间。
- **对比方法**：
  - 高效方法：CoEX、MobileStereoNet-2D/3D、Fast-ACVNet、Fast-ACVNet+、Lite-CREStereo++、LightStereo-M/L、BANet-2D/3D。
  - 百万级训练高效方法：LightStereo-M*、BANet-2D*、StereoAnything-L†。
  - 高精度参考：Selective-IGEV‡、FoundationStereo。
- **公平性设置**：作者在本地统一重评估基线，固定权重；表 3 分为“仅 SceneFlow 训练”和“允许百万级数据但排除目标域”两组；MACs 统一分辨率测量。
- **主要结果**：
  - 百万级设置下，Lite Any Stereo 在四个零样本基准上取得高效方法最佳：KITTI 2012 D1 **3.04**、KITTI 2015 D1 **3.87**、ETH3D Bad 1.0 **3.53**、Middlebury Bad 2.0 **7.51**，仅 **33G MACs**。
  - 与 Selective-IGEV（3619G）相比精度相当或更优，计算量不足其 1%；但仍明显落后 FoundationStereo（12824G）。
  - DrivingStereo weather 总体 D1 **8.74**、EPE **1.80**，优于教师 FoundationStereo 的 10.71/2.22。
  - KITTI leaderboard 微调版本在高效方法中排名第 1：KITTI 2012 3-noc **1.09**、3-all **1.49**；KITTI 2015 4-noc **0.76**、4-all **1.04**、D1-all **1.71**。
  - 推理时间：GTX 1080 **21 ms**、RTX 4090 **19 ms**、A5000 **23 ms**、A100 **17 ms**；2K 输入约 **2.5 GB** 显存。

## 4. 资源与算力

- **训练硬件**：使用 **NVIDIA A100 GPU**，但论文未明确说明 GPU 数量。
- **训练步数**：Stage 1/2/3 分别为 **150K、50K、100K steps**，总 batch size **176**。
- **优化设置**：AdamW，one-cycle 学习率，峰值 \(2\times10^{-4}\)；输入随机裁剪 256×512，随后在 320×736 上微调；\(D_{\max}=192\)。
- **未明确信息**：未报告总 GPU 小时、GPU 数量、训练总时长、能耗等；因此无法精确复现算力成本。
- **推理资源**：表 7 在 GTX 1080、RTX 4090、A5000、A100 上本地统一测试；2K 输入显存约 2.5 GB。

## 5. 实验数量与充分性

- **实验规模**：
  - 主零样本表覆盖 **4 个基准**、多类基线；
  - 额外 **DrivingStereo weather** 域内/跨天气实验；
  - **KITTI leaderboard** 测试集实验；
  - 表 2 包含 **7 组消融**：聚合结构、3D 核大小、2D 层选择、3D 比例、训练策略、蒸馏方式、三阶段效果；
  - 表 6 将训练策略迁移到 **LightStereo-M 与 BANet-2D** 两种架构；
  - 表 7 在 **4 种 GPU** 上测速；
  - 图 6、图 7 提供训练阶段和定性对比。
- **充分性评价**：整体较充分，覆盖零样本、域内、榜单、消融、跨架构训练策略和效率分析；对“架构设计 + 训练策略”均有拆解。
- **公平性评价**：
  - 优点：统一本地重评估、固定权重、统一 MACs 分辨率，并区分训练数据预算。
  - 注意点：部分基线结果来自原论文或带 †/‡ 标记，训练数据规模与伪标签策略不完全一致；消融表说明为 200K 迭代，而 4.3 正文写 100K 迭代，存在表述不一致；未报告多次运行方差或置信区间；Middlebury 主表为半分辨率非遮挡设置，完整设置放在补充材料。

## 6. 主要结论与发现

- 超轻量立体匹配模型可以在百万级数据与合理训练策略下获得强零样本泛化能力，打破“高效模型缺乏零样本能力”的常见认知。
- **混合 3D-2D 代价聚合**有效：少量 3D 卷积即可提供视差维几何感知，ConvNeXt 2D 分支提供低成本空间细化；3D 比例过大反而在有限计算预算下不利。
- **三阶段训练**普遍有效：合成监督 → 自蒸馏 → 真实无标注数据伪标签蒸馏，可显著缩小 sim-to-real 差距，并可迁移到其他高效架构。
- 在高效方法中取得领先零样本精度，且推理速度和显存占用适合资源受限平台；但与使用深度先验的 FoundationStereo 仍有明显精度差距。
- 真实数据质量比单纯规模更重要；低质量或窄域数据可能损害第三阶段零样本性能。

## 7. 优点

- **效率突出**：33G MACs，约为 Selective-IGEV 的不到 1%，并在多 GPU 上保持最快推理；2K 输入仅约 2.5 GB 显存。
- **架构设计有针对性**：不盲目堆叠 3D 卷积，而是用极小比例 3D 分支保留视差结构感知，配合 ConvNeXt 2D 聚合，兼顾精度与成本。
- **训练策略系统且可迁移**：三阶段策略在 LightStereo-M、BANet-2D 上均带来提升，说明不是单一架构特例。
- **零样本评测较全面**：覆盖 KITTI、ETH3D、Middlebury、DrivingStereo weather 和 KITTI leaderboard，并区分训练数据预算。
- **工程部署潜力强**：不依赖单目基础模型先验，推理延迟低、显存小，适合嵌入式、无人机等资源受限场景。
- **消融较细**：对聚合顺序、3D 核、2D 层、3D 比例、蒸馏方式等均有定量比较。

## 8. 不足与局限

- **仍落后深度先验方法**：与 FoundationStereo 等使用基础模型先验的高精度方法相比仍有明显差距；论文也承认这是主要局限。
- **真实高质量数据瓶颈**：高质量真实立体标注稀缺，限制进一步扩展；第三阶段依赖 FoundationStereo 伪标签，可能继承教师偏差。
- **Middlebury 阶段三下降**：作者指出第三阶段在 Middlebury 上略有下降，可能因室内真实数据规模有限。
- **挑战场景鲁棒性不足**：透明物体、反射等困难场景仍可改进。
- **实验公平性细节**：部分基线结果非统一重训；不同方法的训练数据规模、伪标签来源不完全一致；消融迭代数表述存在 100K/200K 不一致；缺少多次运行统计显著性。
- **应用限制**：未验证嵌入式设备实测部署；未讨论时序一致性、不确定性估计；模型 zoo 和不同规模版本仍为未来工作。
- **算力报告不完整**：未给出 GPU 数量、总训练时长/GPU 小时，复现成本不透明。

（完）
