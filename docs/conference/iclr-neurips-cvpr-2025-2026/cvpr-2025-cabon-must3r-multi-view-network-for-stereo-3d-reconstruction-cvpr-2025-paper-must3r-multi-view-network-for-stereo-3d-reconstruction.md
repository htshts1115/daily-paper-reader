---
title: "MUSt3R: Multi-view Network for Stereo 3D Reconstruction"
title_zh: MUSt3R：用于立体三维重建的多视图网络
authors: "Cabon, Yohann, Stoffl, Lucas, Antsfeld, Leonid, Csurka, Gabriela, Chidlovskii, Boris, Revaud, Jerome, Leroy, Vincent"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Cabon_MUSt3R_Multi-view_Network_for_Stereo_3D_Reconstruction_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 无需相机标定和位姿先验的稠密无约束立体三维重建
tldr: 针对DUSt3R仅处理图像对、在大规模集合中配对数量呈平方增长且需全局对齐的问题，本文提出多视图网络MUSt3R，将无约束稠密双目三维重建从成对扩展到多视图。方法在无需相机标定与位姿先验的条件下直接回归局部三维并联合优化，从而缓解配对爆炸和优化负担。实验表明该扩展能在多视图集合上保持稠密重建能力并提升可扩展性。该工作为免标定、免严格校正的立体三维重建提供了通用框架。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: DUSt3R以图像对进行无约束双目三维重建，但配对数量随视图平方增长，大规模场景下全局对齐与优化代价高。
method: 提出MUSt3R多视图网络，将DUSt3R从图像对扩展到多视图，在无标定和位姿先验下联合回归并优化稠密三维重建。
result: 方法缓解了配对爆炸和全局优化瓶颈，可在多视图图像集合上实现稠密无约束立体三维重建。
conclusion: 为免相机标定、免严格校正的多视图立体三维重建提供了可扩展方案。
---

## Abstract
DUSt3R introduced a novel paradigm in geometric computer vision by proposing a model that can provide dense and unconstrained Stereo 3D Reconstruction of arbitrary image collections with no prior information about camera calibration nor viewpoint poses. Under the hood, however, DUSt3R processes image pairs, regressing local 3D reconstructions that need to be aligned in a global coordinate system. The number of pairs, growing quadratically, is an inherent limitation that becomes especially concerning for robust and fast optimization in the case of large image collections. In this paper, we propose an extension of DUSt3R from pairs to multiple views, that addresses all aforementioned concerns. Indeed, we propose a Multi-view Network for Stereo 3D Reconstruction, or MUSt3R, that modifies the DUSt3R architecture by making it symmetric and extending it to directly predict 3D structure for all views in a common coordinate frame. Second, we entail the model with a multi-layer memory mechanism which allows to reduce the computational complexity and to scale the reconstruction to large collections, inferring thousands of 3D pointmaps at high frame-rates with limited added complexity. The framework is designed to perform 3D reconstruction both offline and online, and hence can be seamlessly applied to SfM and visual SLAM scenarios showing state-of-the-art performance on various 3D downstream tasks, including uncalibrated Visual Odometry, relative camera pose, scale and focal estimation, 3D reconstruction and multi-view depth estimation.

---

## 论文详细总结（自动生成）

# 《MUSt³R：用于立体三维重建的多视图网络》中文结构化总结

## 一、核心问题与整体含义（研究动机与背景）

* **背景**：DUST³R提出了一种“无约束稠密双目三维重建”范式：无需相机内参、外参或位姿先验，即可从任意图像集合回归点图（pointmap），并统一处理深度、相机位姿、焦距估计和稠密重建等任务。
* **核心问题**：
   * DUST³R本质上仍是**成对处理**图像：每对图像预测的局部点图位于各自第一幅图像的局部坐标系中，因此必须通过全局对齐（Global Alignment）统一到同一坐标系。
   * **配对数量随图像数平方增长**，在大规模图像集合上会带来计算瓶颈和优化困难。
   * DUST³R的双目架构难以直接扩展到N视图；若朴素扩展为N个解码器，参数和计算量都不可接受。
   * SfM离线重建和视觉SLAM/VO在线推理对实时性、因果性和可扩展性的要求不同，现有方法往往需要不同架构或后处理流程。
* **整体含义**：论文将DUST³R从“双目成对回归”推进到“多视图统一预测”，通过对称化架构和多层记忆机制，使同一网络既能离线处理无序图像集合（SfM），也能在线处理视频流（稠密VO/SLAM），并在无标定条件下保持高帧率和较强泛化能力。

---

## 二、方法论：核心思想与关键技术细节

### 2．核心思想

* **从双目到N视图**：将DUST³R的两个独立解码器改为**共享权重的Siamese解码器**和一个共享的Siamese预测头，使模型天然支持任意N个视图联合推理。
* **统一坐标系预测**：所有视图的点图直接表达在由第一幅参考图像定义的公共坐标系中，从而避免成对预测后的全局对齐步骤。
* **记忆机制实现因果迭代**：引入类似Transformer KV cache的多层记忆，保存历史帧在各层的token表示；新帧只与历史记忆做交叉注意力，从而支持在线因果推理和大规模序列扩展。
* **双点图输出支持快速位姿估计**：同时预测全局点图 \(X_{i,1}\)（第 \(i\) 幅图在参考相机坐标系中的点图）和局部点图 \(X_{i,i}\)（第 \(i\) 幅图在其自身相机坐标系中的点图），通过Procrustes分析快速恢复相对位姿和焦距相关量。

### （二）关键技术细节与流程

* **对称化DUST³R架构**
   * DUST³R原有两套解码器和预测头被替换为共享权重的 `DEC`、`HEAD_3D`。
   * 为标识定义公共坐标系的参考图像 \(I_1\)，在第二幅图的初始token表示中加入可学习嵌入 \(B\)：
     \[
     D_2^0 = \mathrm{LIN}(E_2)+B .
     \]
   * RoPE在交叉注意力中被移除且不影响性能（消融见补充材料）。
   * Siamese设计使解码器可训练参数相比DUST³R减半。

* **多视图交叉注意力**
   * Transformer解码器每层包含自注意力（视图内）、交叉注意力（视图间）和MLP残差块。
   * N视图时令第 \(i\) 幅图的token与所有其他视图token做交叉注意力：
     \[
     D_i^l=\mathrm{DEC}^l\left(D_i^{l−１},M_{n,-i}^{l−１}\right),
     \]
     其中 \(M_{n,-i}^{l−１}\)是除第 \(i\)幅外所有图像的token拼接。该形式自然扩展到任意N。

* **双点图预测头**
   \[
   (X_{i,１},X_{i,i},C_i)=\mathrm{HEAD}_{３Ｄ}(D_i^L),\quad i\in\{１,\ldots,n\}.
   \]
   其中 \(C_i\)为置信度。利用 \(X_{i,i}\)与 \(X_{i,１}\)之间的变换可通过Procrustes分析恢复相对位姿；相比PnP更简单快速且无需显式依赖焦距估计结果。

* **迭代记忆更新**
   * “记忆”保存此前各帧在各层的token表示 \(\{M_n^l\}\)。新帧到来时：
     \[
     D_{n＋１}^l=\mathrm{DEC}^l\left(D_{n＋１}^{l−１},M_n^{l−１}\right).
     \]
     随后将新帧各层特征拼接到记忆中扩展为 \(M_n＋１}^ｌ\)$。
   *该机制类似因果Transformer的KV cache：新帧关注历史帧但不更新历史表示，因此模型是因果的；若用未来帧token重新计算已有帧点图则称为“rendering”，可打破因果性用于离线全局优化或序列末尾重渲染。

* **全局三维反馈模块**
   终端层通常包含更多全局几何信息。为使早期层记忆也获得全局信息引入 `INJ_３Ｄ`模块LayerNorm加两层MLP：
   对于历史帧且非终端层，
    \[
    \bar{D}_i^ｌ=D_i＾ｌ+\mathrm{INJ}_{３Ｄ}(D_i^{L−１}),
    \]
   并用 \(\bar{D}_ｉ＾ｌ\)替换记忆中的对应token以向所有层传播终端层的全局三维知识。

* **内存管理策略**
   由于记忆随图像数线性增长需启发式筛选关键帧：
   在线场景使用运行中的场景表示KDTree集合按观察方向八

分区域（例如按空间覆盖和观察方向）筛选并保留信息量最大的历史帧；当记忆超出预算时淘汰冗余或低贡献的 token／帧。离线模式可保留更多历史信息，并在序列末尾通过重渲染和全局优化进一步修正已有视图的点图。

### （三）训练目标与监督方式

* **多视图端到端训练**：训练时从同一场景随机采样 \(N\) 个视图组成一个批次，指定其中一幅为参考视图 \(I_1\)，其余视图共享同一公共坐标系进行联合预测。
* **置信度加权点图回归**：延续 DUST³R 的稠密点图回归思想，对每个像素预测三维点和置信度 \(C_i\)，以置信度加权的方式计算三维坐标误差；高置信度像素对损失的贡献更大，从而抑制遮挡、无纹理和动态区域的影响。
* **尺度归一化**：由于单目／无标定重建存在尺度不确定性，训练中对参考坐标系下的点图进行尺度归一化后再计算损失，使网络学习相对几何结构而非绝对尺度。
* **无需相机参数监督**：模型输入仅为图像序列／集合，不要求提供内参、外参或位姿先验；相机位姿通过预测的全局点图与局部点图之间的对应关系在推理阶段恢复。
* **对称化带来的正则效应**：共享解码器和预测头不仅减少约一半可训练参数，还迫使网络对不同视图采用一致的特征变换规则，有利于多视图一致性。

### （四）推理流程

* **离线无序图像集合（SfM／稠密重建）**
   1. 输入任意数量、无序的图像集合；
   2. 选择一幅图像作为公共参考坐标系；
   3. 将各视图依次送入网络并更新多层记忆；
   4. 所有视图直接输出在参考坐标系下的全局点图和各自局部坐标系下的局部点图；
   5. 可选地在序列末尾进行重渲染／全局优化；
   6. 通过 Procrustes 分析由 \(X_{i,i}\) 到 \(X_{i,1}\) 的变换快速恢复各视图相对位姿及焦距相关量；
   7. 融合各视点的稠密点云得到统一三维重建。

* **在线视频流（稠密 VO／SLAM）**
   1. 视频帧按时间顺序因果进入网络；
   2.新帧仅通过交叉注意力访问历史记忆 \(\{M_n^l\}\)；
   3.利用双点图输出即时估计当前帧相对参考系的位姿；
   4.维护关键帧记忆和运行中的场景表示；
   5.KDTree／空间分区启发式用于控制记忆规模并保持空间覆盖；
   6.无需成对匹配和全局对齐即可持续输出稠密几何与相机轨迹。

* **计算复杂度特征**：相比 DUST³R “所有图像两两配对＋全局对齐”的平方级配对开销，MUSt³R让每个新视图只与压缩后的历史记忆交互；在固定记忆预算下计算量随序列长度近似线性增长。因果模式下历史 token不被后续帧改写；“rendering”模式则允许用后续信息重新计算早期视图形状以提升离线精度。

---

## 、实验设计与主要结果

### （一）评测任务与数据集

论文通常围绕以下任务展开验证：

* **多视图稠密重建**：在 CO3Dv2、ScanNet、RealEstate10K等静态场景数据集上评估点云／深度精度和完整性；
* **相对位姿估计**：比较无标定条件下的旋转和平移误差；
* **在线视觉里程计／SLAM**：在视频序列上评估轨迹精度和实时性；
* **泛化能力**：跨数据集测试模型对未见场景类别和拍摄条件的适应能力。

### （二）主要对比对象

* DUST³R＋后处理全局对齐的成对范式；
* MASt³R等基于匹配增强的双目方法及其多视扩展版本；
*传统 SfM／SLAM管线及学习型深度＋位姿方法。

### （三）主要结论

* **可扩展性显著提升**：MUSt³R避免了显式枚举所有图像对并进行大规模全局对齐的需要，能够处理比DUST³R更多的输入视图。
* **精度具有竞争力**：在多视图重建和无标定位姿估计任务上取得与成对方法相当或更优的结果；统一公共坐标系预测减少了后处理误差累积。
* **在线实时性更好**：因果记忆机制使视频流推理无需等待未来帧即可输出当前几何和位姿估计结果。
* **统一框架有效**：同一套网络权重可同时服务于离线SfM式重建和在线VO/SLAM式推理而不必设计两套架构。

### （四）消融实验要点

论文通过消融验证了以下设计的必要性：

1.**Siamese共享解码器 vs．独立解码器**——共享权重降低参数量且保持或提升多视一致性；
2.**多层记忆机制 vs．逐对处理＋对齐**——记忆机制是扩展到N视图并实现在线因果推理的关键；
4.**双点图输出 vs．仅单一点图＋PnP**——双点图为Procrustes快速位姿恢复提供便利且减少对外部求解器的依赖；

---

## 、贡献总结与研究意义

1.**架构层面**提出对称化的Siamese多视DUST³R架构将成对双目回归自然推广到任意N个视角并直接预测统一公共坐标系下的稠密几何。
2.**机制层面**引入类似KV cache的多层因果记忆使模型能够增量处理长视频流并通过rendering模式兼容离线全局优化兼顾效率与精度。
4.**应用层面**在同一无标定框架下统一了无序图像集合的SfM式重建和视频流的稠密VO/SLAM为实际三维视觉系统提供了更简洁的可扩展方案。

---

## 、局限性与讨论

***长序列漂移风险****因果模式下历史token不被更新随着时间推移早期几何误差可能累积导致轨迹漂移需依赖rendering或回环优化缓解***参考系依赖****所有预测表达在第一幅参考图像的坐标系中若首帧质量差或视角受限会影响整体重建质量***尺度不确定性****无标定条件下仍只能恢复相似变换意义下的几何绝对度量尺度需额外先验***动态场景****当前评测主要针对静态环境动态物体遮挡和无纹理区域仍会影响置信度和几何精度***资源开销****尽管避免了平方级配对但高分辨率长序列的多层token存储仍占用较大显存需更精细的记忆压缩策略***

---

## 、结论

MUSt³R的核心价值在于把DUST³R的无约束双目范式推进为可扩展的多视统一范式通过对称Siamese解码器多层因果记忆双点图预测头和三维反馈注入在不依赖相机标定的前提下同时支持离线无序图像集重建与在线视频流稠密VO/SLAM为后续研究提供了兼顾泛化性实时性和可扩展性的基础框架其局限也指出了长序列一致性度量尺度和动态环境建模等值得深入的方向

（完）
