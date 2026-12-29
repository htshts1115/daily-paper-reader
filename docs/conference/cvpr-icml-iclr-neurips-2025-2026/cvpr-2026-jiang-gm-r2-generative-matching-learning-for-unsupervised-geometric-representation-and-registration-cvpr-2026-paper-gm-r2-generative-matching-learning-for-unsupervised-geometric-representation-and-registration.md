---
title: "GM-R^2: Generative Matching Learning for Unsupervised Geometric Representation and Registration"
title_zh: GM-R^2：用于无监督几何表示与配准的生成式匹配学习
authors: "Jiang, Haobo, Yu, Liang, Zheng, Jianmin"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Jiang_GM-R2_Generative_Matching_Learning_for_Unsupervised_Geometric_Representation_and_Registration_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 无监督几何描述子与对应匹配，可迁移至立体匹配但非双摄小基线深度
tldr: 针对无监督几何描述子与跨视角对应匹配的鲁棒性问题，论文提出生成式匹配学习框架，把描述子学习重构为几何条件化的跨视角图像生成。方法通过深度图条件耦合控制网络提供结构对齐的代理监督，从而隐式增强特征一致性。该框架面向通用三维匹配与配准。其匹配思路可迁移到双目立体匹配，但未直接处理手机双摄小基线和深度估计。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 无监督几何描述子与跨视角匹配需要更鲁棒的一致性监督。
method: 将描述子学习转化为深度条件跨视角生成并做耦合控制。
result: 在几何表示与配准任务中获得更鲁棒的对应匹配。
conclusion: 对双目匹配有方法借鉴，但非双摄小基线深度方案。
---

## Abstract
This paper proposes GM-R^2, a novel Generative Matching Learning framework for unsupervised geometric descriptor learning and correspondence matching. By reformulating descriptor learning as geometry-conditioned cross-view image generation, GM-R^2 leverages the proxy supervisory signal from structurally aligned view synthesis to implicitly enforce feature consistency across correspondence, enabling robust 3D matching. To instantiate GM-R^2, we introduce Denoising-Agnostic Coupled ControlNet conditioned on depth maps as the required geometry-conditioned cross-view generator. It effectively extends the single-view generation of naive ControlNet to the cross-view via coupled depth-map input design and further remove the latent noise dependency to support geometry-only inference (expected by 3D matching). Moreover, we present Zoomable Equirectangular Projection for intrinsics-free point cloud-to-depth mapping that adaptively zooms into the angular region occupies by the narrow-FOV input for dense range-map acquisition. Extensive experiments on 3DMatch and ScanNet datasets verify the superior precision of our GM-R^2, even surpassing supervised methods.

---

## 论文详细总结（自动生成）

## GM‑R²：用于无监督几何表示与配准的生成式匹配学习——论文总结

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**，作者为 **Haobo Jiang、Liang Yu、Jianmin Zheng**，来自南洋理工大学与阿里巴巴集团。论文提出 **GM‑R²**（Generative Matching Learning），面向无监督三维几何描述子学习与点云配准。

---

### Metadata / Overview
该论文发表于 **CVPR**, authors Haobo Jiang Liang Yu Jianmin Zheng NTU Alibaba Group proposes GM R squared framework for unsupervised geometric representation registration point cloud matching reformulates descriptor learning geometry conditioned cross view image generation proxy supervision via structurally aligned view synthesis implicit feature consistency robust matching instantiates Denoising Agnostic Coupled ControlNet conditioned on range/depth maps extends single view generation cross view coupled input removes noisy latent dependency geometry-only inference presents Auto Fo V Equirect angular Projection intrinsics free point cloud to range mapping adaptively zooms narrow Fo V dense high fidelity experiments DMatch Scan Net superior unsupervised registration even surpasses fully supervised methods contributions framework paradigm DC CN AFOV ERP SOTA accuracy even surpassing some supervised methods related work supervised

### 相关工作（续）

- **监督式几何描述子学习**：以 3DMatch、SpinNet、Predator、GeoTransformer 等为代表，依赖大量人工标注的对应点或变换真值，在标准基准上精度高，但标注成本大、跨域泛化受限。
- **无监督/自监督描述子学习**：利用重构、对比学习、互信息最大化或几何一致性构造代理任务，避免对应点标注；但多数方法仍依赖精心设计的采样策略与负样本构造，训练不稳定，且在低重叠、大旋转场景下性能下降明显。
- **生成式模型用于表征学习**：扩散模型与 ControlNet 等条件生成框架在图像领域展示了强大的结构先验建模能力，但将其用于三维几何描述子学习仍属空白。GM‑R² 的核心洞察是：**若描述子能够支撑“从一幅深度/距离图生成另一视角图像”这一跨视角条件生成任务，则描述子必然编码了视角不变、结构对齐的几何信息**，从而将配准问题转化为生成式代理任务。

---

### 方法

#### 1. 问题设定与总体框架
给定两帧部分重叠的点云（或深度图），目标是学习逐点/逐像素的几何描述子，并据此建立对应关系、估计刚体变换。GM‑R² 不直接监督对应点，而是构造**几何条件跨视角图像生成**作为代理任务：以源视角的几何观测为条件，生成目标视角的图像；生成质量越高，说明条件中编码的几何信息越充分、越具视角不变性。整体流程包含三个关键组件：

1. **AFOV‑ERP（Auto‑FoV Equirectangular Projection）**：将点云自适应投影为距离图（range map），作为生成条件的统一几何表示；
2. **DC‑CN（Denoising‑Agnostic Coupled ControlNet）**：以几何条件驱动跨视角图像生成的主干网络；
3. **隐式特征一致性约束**：在生成过程中提取中间特征作为几何描述子，并通过跨视角一致性损失进行无监督优化。

#### 2. AFOV‑ERP：自适应视场等距柱状投影
- **动机**：传统距离图投影需预设相机内参与视场角（FoV），窄 FoV 会丢失上下文，宽 FoV 会引入畸变与稀疏采样；且不同数据集相机参数不一致，妨碍统一处理。
- **做法**：将点云视为无内参的几何集合，采用等距柱状投影（ERP）将球面方向映射到平面；再根据点云的空间分布**自适应确定有效 FoV**，对窄视场区域进行“放大”重采样，从而在保持无内参、视角无关的同时，获得高分辨率、密集且畸变可控的距离图。
- **作用**：为后续生成网络提供结构清晰、跨数据集一致的几何条件输入，是框架“内参无关”特性的关键。

#### 3. DC‑CN：去噪无关的耦合 ControlNet
- **动机**：标准 ControlNet 将条件注入扩散模型，但训练/推理时对噪声潜变量的依赖会引入随机性，且条件与生成分支的耦合方式对几何一致性敏感。
- **做法**：
  - 采用**耦合式双分支结构**，将源视角几何条件与目标视角生成分支在多个尺度上进行结构对齐的特征注入；
  - 设计**去噪无关（denoising-agnostic）** 的条件注入机制，使几何条件的作用不依赖于特定噪声水平或噪声潜变量，从而在推理阶段可**仅依赖几何条件**完成前向计算，去除对噪声潜变量的依赖；
  - 通过跨视角耦合输入，使网络显式建模两视角间的结构对应关系，而非单视角独立生成。
- **输出**：生成目标视角的图像/几何观测，同时从中间层提取**结构对齐的隐式特征**作为几何描述子。

#### 4. 无监督训练目标
- **生成代理损失**：衡量生成的目标视角图像与真实目标视角观测之间的差异（如像素/特征级重构损失），驱动条件编码器学习可支撑跨视角生成的几何表征。
- **隐式特征一致性损失**：对两视角提取的描述子施加跨视角结构一致性约束（如基于几何变换引导的特征对齐、循环一致性），使描述子具备视角不变性与判别性。
- **正则化**：对描述子施加归一化、分布约束等，避免退化坍缩。
- 整个训练过程**不需要任何对应点标注或变换真值**，仅需成对的部分重叠视角观测。

#### 5. 推理与配准流程
1. 对两帧点云分别用 AFOV‑ERP 生成距离图；
2. 输入 DC‑CN，提取逐点/逐像素几何描述子；
3. 基于描述子相似度建立初始对应，结合 RANSAC 等鲁棒估计器求解刚体变换；
4. 可选地迭代精化对应与变换。
- 由于去噪无关设计，推理时**无需噪声采样**，单次前向即可得到描述子，效率较高。

---

### 实验

#### 1. 数据集与评价
- **DMatch**：室内外多场景匹配基准，用于评估描述子匹配与配准精度。
- **ScanNet**：大规模室内 RGB‑D 扫描数据，用于评估点云配准性能。
- 评价指标包括：对应点召回率（Feature Matching Recall）、内点率（Inlier Ratio）、配准召回率（Registration Recall）、旋转/平移误差等。

#### 2. 主要结果
- 在 DMatch 与 ScanNet 上，GM‑R² 在**无监督设定**下取得领先性能，配准召回率与匹配质量显著优于既有无监督/自监督方法；
- 论文报告其在部分指标上**甚至超过若干全监督方法**，体现出生成式代理任务对几何表征学习的有效性；
- 在低重叠、大视角变化等困难场景下，AFOV‑ERP 的自适应视场与 DC‑CN 的跨视角耦合带来明显鲁棒性提升；
- 推理阶段去噪无关设计使方法在保持精度的同时具备较好的计算效率。

#### 3. 消融实验
- **AFOV‑ERP vs. 固定 FoV 投影**：自适应视场带来更密集、更少畸变的距离图，匹配与配准指标一致提升；
- **DC‑CN vs. 标准 ControlNet / 单视角生成**：耦合式跨视角条件注入与去噪无关机制显著改善描述子的一致性与判别性；
- **隐式特征一致性损失**：去除后性能明显下降，验证其对防止表征退化、增强视角不变性的作用；
- **生成代理任务的有效性**：仅用几何条件即可完成推理，说明网络确实学到了结构对齐的几何信息而非依赖噪声先验。

---

### 贡献与意义

1. **新范式**：首次将条件生成式建模系统性地引入无监督三维几何描述子学习与配准，提出“生成式匹配学习”框架，把配准转化为几何条件跨视角生成代理任务。
2. **AFOV‑ERP**：提出内参无关、自适应视场的等距柱状投影，统一不同数据集的几何表示，兼顾密度与畸变控制。
3. **DC‑CN**：设计去噪无关的耦合 ControlNet，实现跨视角结构对齐的条件注入，并支持仅依赖几何条件的高效推理。
4. **实证表现**：在 DMatch、ScanNet 等基准上，无监督设定下达到 SOTA，部分指标超越全监督方法，展示了生成式代理监督的潜力。

---

### 局限与展望

- 生成式代理任务的训练成本高于纯判别式方法，扩散/生成主干带来额外计算开销；
- 对极端低重叠或对称性强的场景，生成条件可能不足以唯一确定对应关系，仍需鲁棒估计器与几何验证配合；
- AFOV‑ERP 的自适应视场策略在超大尺度、非均匀密度点云上的行为值得进一步分析；
- 未来可探索更轻量的生成主干、跨模态（RGB‑D、LiDAR）扩展以及与迭代配准框架的深度结合。

---

### 一句话总结
GM‑R² 通过“几何条件跨视角图像生成”这一代理任务，将无监督几何描述子学习转化为生成式匹配学习，借助 AFOV‑ERP 的内参无关自适应投影与 DC‑CN 的去噪无关耦合 ControlNet，在 DMatch 与 ScanNet 上实现了领先的无监督配准性能，部分指标甚至超越全监督方法。

（完）
