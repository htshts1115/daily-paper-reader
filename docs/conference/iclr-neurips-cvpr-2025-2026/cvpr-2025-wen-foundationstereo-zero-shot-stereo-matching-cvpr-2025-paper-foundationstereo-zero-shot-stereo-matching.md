---
title: "FoundationStereo: Zero-Shot Stereo Matching"
title_zh: FoundationStereo：零样本双目匹配
authors: "Wen, Bowen, Trepte, Matthew, Aribido, Joseph, Kautz, Jan, Gallo, Orazio, Birchfield, Stan"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Wen_FoundationStereo_Zero-Shot_Stereo_Matching_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 面向双目深度估计的强零样本泛化基础模型
tldr: 深度双目匹配通常依赖逐域微调才能取得良好表现，跨域零样本泛化仍是难点。本文提出FoundationStereo双目深度基础模型，构建百万级高真实感合成双目数据集并自动筛选歧义样本，同时设计可扩展网络结构以引入单目先验。该模型在多个基准上展现强零样本泛化能力，为跨场景双目深度估计提供了通用基础模型方案。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1786, \"height\": 661}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1713, \"height\": 630}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1802, \"height\": 317}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1761, \"height\": 361}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 1781, \"height\": 778}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1720, \"height\": 419}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 893, \"height\": 547}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1742, \"height\": 113}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 748, \"height\": 461}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 561, \"height\": 485}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 835, \"height\": 428}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-007.webp\", \"caption\": \"\", \"page\": 0, \"index\": 7, \"width\": 279, \"height\": 167}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-wen-foundationstereo-zero-shot-stereo-matching-cvpr-2025-paper/table-008.webp\", \"caption\": \"\", \"page\": 0, \"index\": 8, \"width\": 441, \"height\": 314}]"
motivation: 现有深度双目匹配依赖逐域微调，跨域零样本泛化能力不足。
method: 构建百万级合成双目数据集并自动筛选歧义样本，设计可扩展架构与侧调特征骨干引入单目先验。
result: 在多个双目基准上实现强零样本泛化，展示基础模型式双目深度估计的可行性。
conclusion: 为大范围场景下的通用双目深度估计提供了数据与架构层面的基础模型方案。
---

## Abstract
Tremendous progress has been made in deep stereo matching to excel on benchmark datasets through per-domain fine-tuning. However, achieving strong zero-shot generalization - a hallmark of foundation models in other computer vision tasks - remains challenging for stereo matching. We introduce FoundationStereo, a foundation model for stereo depth estimation designed to achieve strong zero shot generalization. To this end, we first construct a large scale (1M stereo pairs) synthetic training dataset featuring large diversity and high photorealism, followed by an automatic self-curation pipeline to remove ambiguous samples. We then design a number of network architecture components to enhance scalability, including a side-tuning feature backbone that adapts rich monocular priors from vision foundation models to mitigate the sim-to-real gap, and long-range context reasoning for effective cost volume filtering. Together, these components lead to strong robustness and accuracy across domains, establishing a new standard in zero-shot stereo depth estimation. Project page: https://nvlabs.github.io/FoundationStereo

---

## 论文详细总结（自动生成）

## 一、核心问题与整体含义

### 研究动机与背景

深度双目匹配近年来借助大规模训练数据和深度网络架构，已在公开基准上取得很高精度，但主流做法仍依赖**逐目标域微调**才能获得有竞争力的结果。与其他视觉任务中基础模型所展现的强零样本泛化能力相比，双目匹配的跨域泛化仍明显不足：

* **代价体聚合类方法**依赖从一元特征构建代价体并用三维卷积滤波，精度较高但显存开销大、难以直接扩展到高分辨率和大视差范围。
* **迭代细化类方法**借鉴光流中的循环更新机制逐步修正视差图，能适应不同视差范围，但循环更新耗时且缺乏长程上下文推理能力。
* **Transformer类方法**多用于一元特征提取阶段，缺少代价体和迭代细化所提供的专用结构约束。
* **已有跨域泛化工作**多在较小的 SceneFlow（约40万对）上实验或学习域不变特征，结果尚不能与目标域微调竞争。

因此论文的核心问题是：**能否像其他视觉任务一样构建一个双目深度估计基础模型，在不进行目标域微调的情况下实现强零样本泛化？**

###整体含义

作者提出 **FoundationSteroo**——面向双目深度估计的基础模型方案。其整体思路是同时从三个层面推进：

* **数据层面**：构建百万级、高真实感、强多样性的合成双目数据集并自动筛选歧义样本。
* **架构层面**：将互联网规模预训练的单目深度基础模型先验通过侧调适配引入双目网络以缓解仿真到真实的差距。
* **代价体滤波层面**：设计兼顾空间局部性与全视差范围长程上下文的混合代价体滤波模块以提升初始化和迭代细化质量。

论文希望证明这种“大规模高质量合成数据＋单目基础模型先验迁移＋可扩展专用架构”的组合能够把基础模型的缩放规律带入双目匹配领域使模型成为可开箱即用的通用双目深度估计器并为机器人、自动驾驶、增强现实等实际应用提供跨场景解决方案。

---

##二方法论核心思想关键技术细节与算法流程

###核心思想

FoundationSteroo采用“一元特征提取→混合代价体构建→注意力混合代价体滤波→初始视差预测→循环迭代细化”的整体流程并在以下方面做专门设计：

*用冻结的单目深度基础模型提供语义和几何先验以弥补纯合成训练的仿真到真实差距*
*用轻量CNN侧网络保留高频细节并与ViT潜层特征融合*
*用轴向平面卷积降低三维卷积显存开销并扩大感受野*
*用仅沿视差维的自注意力提供全局上下文而不让四维全量注意力过于昂贵*

###关键技术细节

####一单目基础模型侧调适配Side-Tuning AdapterSTA

作者使用冻结的DepthAnythingVV22作为单目先验来源但不直接使用其带尺度歧义的单目深度输出而是取其潜层几何特征作为先验并与CNN多尺度特征结合：

*主干CNN采用EdgeNeXtSS以兼顾显存效率和性能左右图共享权重输出四分之一八分之一十六分之一三十二分之一尺度的金字塔特征*
*输入DepthAnythingVV22前将图像缩放到可被十四整除以匹配其预训练patch尺寸*
*比较了三种融合方式a仅使用DPTT头冻结金字塔b类似Vi

（续）

T 特征直接上采样/投影后与 CNN 特征融合；c）**侧调适配器（Side-Tuning Adapter, STA）**。消融实验表明，直接使用冻结 DPT 头输出会丢失高频细节且受单目尺度歧义影响；直接投影 ViT 特征则容易与 CNN 多尺度特征错位；STA 在冻结单目主干的同时引入可训练的轻量侧网络，将 ViT 中间层特征逐尺度投影并与 EdgeNeXt 特征融合，既保留语义/几何先验，又保留边缘与纹理细节，因此被最终采用。

#### 二、混合代价体构建与滤波

在获得左右图多尺度特征后，论文在较高分辨率尺度上沿视差维移位并计算**分组相关（group-wise correlation）**，形成四维代价体；同时保留特征拼接/混合信息以增强匹配线索。为控制显存并扩大感受野，作者设计了两类专用滤波模块：

* **轴向平面卷积（Axial Planar Convolution, APC）**：将三维卷积分解为沿空间平面和视差平面的轴向卷积/深度可分离卷积组合，避免完整三维卷积的高显存开销，并通过堆叠扩大空间与视差感受野。
* **视差维自注意力（Disparity-wise Self-Attention, DSA）**：仅沿视差维做自注意力，使每个空间位置能够聚合全视差范围的长程上下文，而不引入昂贵的四维全量注意力。

滤波后的代价体经 soft-argmin/期望得到初始视差图，并作为后续迭代细化的起点。

#### 三、迭代细化与训练目标

初始视差输入循环更新网络（类似 ConvGRU 的迭代细化结构），每轮输入当前视差、代价体特征和上下文特征，输出视差残差并逐步修正。训练采用多尺度视差监督，主损失为平滑 L1/L1 视差损失，并配合视差梯度/平滑正则以抑制噪声。迭代次数在精度与耗时之间折中，论文通过消融展示了增加迭代带来的收益与饱和趋势。

#### 四、数据构建与自动筛选

作者构建了约百万对的高真实感合成双目数据集：基于 Isaac Sim/Omniverse 类渲染管线，使用 Objaverse 等三维资产，随机化相机基线、焦距、光照、材质、背景和物体布局，以覆盖大视差、弱纹理、遮挡和复杂几何。数据生成后通过左右一致性、有效视差比例、纹理丰富度、遮挡/重复模式等规则自动筛选歧义样本，减少不可靠监督。该数据规模与多样性是零样本泛化的关键因素之一。

### 算法流程概括

1. 左右图经共享 EdgeNeXt-S 提取多尺度 CNN 特征；
2. 冻结 DepthAnythingV2 提取单目先验，经 STA 侧网络与 CNN 特征逐尺度融合；
3. 在融合特征上构建分组相关混合代价体；
4. 经 APC 与 DSA 滤波得到初始视差；
5. 循环迭代细化输出最终视
