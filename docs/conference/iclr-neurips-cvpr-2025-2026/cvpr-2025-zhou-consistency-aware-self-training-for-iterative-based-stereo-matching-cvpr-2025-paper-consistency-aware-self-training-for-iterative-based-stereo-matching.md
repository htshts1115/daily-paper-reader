---
title: Consistency-aware Self-Training for Iterative-based Stereo Matching
title_zh: 面向迭代式双目匹配的一致性感知自训练
authors: "Zhou, Jingyi, Ye, Peng, Zhang, Haoyu, Yuan, Jiakang, Qiang, Rao, YangChenXu, Liu, Cailin, Wu, Xu, Feng, Chen, Tao"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Zhou_Consistency-aware_Self-Training_for_Iterative-based_Stereo_Matching_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 面向迭代式双目匹配的无标注真实数据自训练框架
tldr: 针对迭代式双目匹配方法高度依赖标注数据、难以利用无标注真实场景的问题，本文提出首个面向迭代式双目匹配的一致性感知自训练框架，采用教师学生模式。方法利用多分辨率预测一致性与迭代预测一致性构建软过滤模块，评估教师伪标签的可靠性。实验表明该框架能有效利用真实无标注数据提升匹配性能，为双目深度模型在真实场景中的部署提供了可行途径。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 迭代式双目匹配性能虽强但高度依赖标注数据，难以利用真实场景中大量无标注图像进行训练。
method: 提出一致性感知自训练框架，以教师学生方式结合多分辨率预测一致性过滤与迭代预测一致性过滤，对伪标签做软性可靠性评估。
result: 实验显示该自训练策略能够有效利用无标注真实数据，缓解大误差区域的振荡预测并提升匹配性能。
conclusion: 为迭代式双目匹配提供了一种无需额外标注即可适配真实场景的自训练范式，有助于双目深度估计的实际落地。
---

## Abstract
Iterative-based methods have become mainstream in stereo matching due to their high performance. However, these methods heavily rely on labeled data and face challenges with unlabeled real-world data. To this end, we propose a consistency-aware self-training framework for iterative-based stereo matching for the first time, leveraging real-world unlabeled data in a teacher-student manner. We first observe that regions with larger errors tend to exhibit more pronounced oscillation characteristics during model prediction.Based on this, we introduce a novel consistency-aware soft filtering module to evaluate the reliability of teacher-predicted pseudo-labels, which consists of a multi-resolution prediction consistency filter and an iterative prediction consistency filter to assess the prediction fluctuations of multiple resolutions and iterative optimization respectively. Further, we introduce a consistency-aware soft-weighted loss to adjust the weight of pseudo-labels accordingly, relieving the error accumulation and performance degradation problem due to incorrect pseudo-labels. Extensive experiments demonstrate that our method can improve the performance of various iterative-based stereo matching approaches in various scenarios. In particular, our method can achieve further enhancements over the current SOTA methods on several benchmark datasets.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：迭代式双目匹配方法（如 RAFT-Stereo、CREStereo、IGEV-Stereo、Selective-IGEV 等）已成为双目匹配主流，性能强，但高度依赖高质量标注数据。
- **核心问题**：真实场景中高质量双目标注获取成本高、甚至不可行，现有标注数据以合成数据为主，导致模型在无标注真实数据上存在域偏移和性能下降。
- **已有自训练方法的不足**：
  - 主要面向基于代价体积（cost volume）的方法，依赖代价体积匹配概率评估伪标签可靠性，难以直接适配以循环单元迭代更新视差的迭代式方法。
  - 可靠性计算类似分类，将极线方向像素视为独立离散标签，忽略极线轴上的空间集中性。
  - 采用“全有或全无”的硬阈值过滤，未区分阈值内伪标签的不同可靠性，也丢弃了阈值外仍有训练价值的样本。
- **整体含义**：论文提出首个面向迭代式双目匹配的一致性感知自训练框架 CST-Stereo，以教师-学生方式利用真实无标注数据，在域内、域适应和域泛化场景中提升模型性能与泛化能力。

## 2. 方法论

### 2.1 核心思想

- 关键观察：**误差较大的区域在模型预测过程中往往表现出更明显的振荡特性**。
- 基于该观察，从两个维度评估教师伪标签可靠性：
  - **空间/分辨率维度**：多分辨率预测一致性。
  - **时间/迭代维度**：迭代优化过程中的预测一致性。
- 不采用二值硬过滤，而是为每个像素分配连续可靠性权重，进行**软过滤**，既抑制错误伪标签，又保留困难区域的学习机会。

### 2.2 整体流程

- 给定标注数据集 \(D_l\) 和无标注数据集 \(D_u\)，先在 \(D_l\) 上训练初始模型，并初始化教师模型 \(T\) 与学生模型 \(S\)。
- 对无标注立体图像对 \(X=(I_l,I_r)\)：
  - 教师模型分别输入上采样、原尺度、下采样图像，得到 \(P^H,P^O,P^L\)。
  - 教师模型迭代预测过程中间结果 \(\{P^i\}\)。
  - 计算多分辨率一致性权重 \(w_{rc}\) 和迭代一致性权重 \(w_{ic}\)。
  - 计算软过滤权重 \(w_{soft}=w_{rc}\odot w_{ic}\)。
  - 学生模型输入强增强图像，得到预测 \(\hat P\)。
  - 用一致性感知软加权损失训练学生。
  - 每隔 \(K\) 次迭代，用 EMA 更新教师参数。

### 2.3 多分辨率预测一致性过滤器 MRPCF

- 教师对高、原、低分辨率图像预测视差，并缩放到同一尺度。
- 计算每个像素在三个分辨率预测间的方差：
  \[
  \sigma_{i,j}=\frac{1}{3}\sum_{r\in\{H,O,L\}}(P'^{r}_{i,j}-\bar P'_{i,j})^2
  \]
- 方差越小，说明跨分辨率预测越一致，可靠性越高。
- 通过 Sigmoid 型软阈值映射得到权重：
  \[
  w_{rc}=\frac{1}{1+e^{-\varepsilon_1(\sigma-\tau_1)}}
  \]
- 其中 \(\tau_1\) 为软阈值，\(\varepsilon_1\) 为尺度因子；方差越大，权重越低。

### 2.4 迭代预测一致性过滤器 IPCF

- 利用迭代式模型后期迭代中相邻预测的差异衡量稳定性。
- 计算后半段迭代中相邻轮次预测差值的平均：
  \[
  \Delta_{i,j}=\frac{1}{\lceil n/2\rceil}\sum_{k\in\{\lceil n/2\rceil,\dots,n\}}|P^{k+1}_{i,j}-P^k_{i,j}|
  \]
- \(\Delta\) 越小，说明预测越稳定、越可靠；振荡越强，越可能位于错误区域。
- 同样通过软阈值映射：
  \[
  w_{ic}=\frac{1}{1+e^{-\varepsilon_2(\Delta-\tau_2)}}
  \]

### 2.5 一致性感知软加权损失与教师更新

- 软过滤权重由两个过滤器相乘得到：
  \[
  w_{soft}=w_{rc}\odot w_{ic}
  \]
- 只有同时被两个过滤器认为可靠的像素才获得较高权重。
- 学生自训练损失：
  \[
  L_{st}=w_{soft}\odot|\hat P-P^O|
  \]
- 教师参数通过 EMA 延迟更新：
  \[
  \theta_T\leftarrow \lambda\theta_T+(1-\lambda)\theta_S
  \]
- 文中设置 \(\varepsilon_1=5,\varepsilon_2=10,\tau_1=2,\tau_2=0.5,\lambda=0.99\)，EMA 更新间隔为 100 次迭代。

## 3. 实验设计

### 3.1 数据集与场景

- **SceneFlow**：合成数据集，约 39,000 对密集标注立体图像，用于预训练。
- **Middlebury 2014**：真实室内高分辨率数据集，23 对训练、10 对测试。
- **KITTI 2015**：真实驾驶场景，200 对训练、200 对测试，稀疏视差标注。
- **ETH3D**：室内外灰度立体图像，27 对训练、20 对测试。
- **Instereo2k**：真实室内数据集，2,050 对立体图像。
- **Holopix50k**：大规模真实场景无标注立体图像，约 50,000 对，用于域泛化实验。

### 3.2 Benchmark 与评价指标

- 在 KITTI 2015、Middlebury、ETH3D 等 leaderboard 上评估。
- 主要指标包括：
  - KITTI：D1-bg、D1-fg、D1-all。
  - Middlebury：bad 1.0、bad 2.0、bad 4.0、Avgerr。
  - ETH3D：bad 1.0、bad 2.0、Avgerr。
  - 域适应/泛化实验中使用 EPE、D1、bad 等指标。

### 3.3 对比方法

- 基线/主流方法：PSMNet、RAFT-Stereo、CREStereo、EAIStereo、DLNR、GMStereo、IGEV-Stereo、Selective-IGEV。
- 自训练变体：CST-RAFT-Stereo、CST-CREStereo、CST-Selective-IGEV。
- 跨域方法：Ada-Selective-IGEV、ZOLE-Selective-IGEV。
- 过滤器对比：DDE、LRC。
- 消融实验主要基于 Selective-IGEV，在 Middlebury 评估集上进行。

### 3.4 实验类型

- **域内性能**：结合标注与无标注真实数据，在 Middlebury、KITTI 2015、ETH3D leaderboard 上对比。
- **域适应性能**：模型在 SceneFlow 预训练后，仅使用目标数据集无标注数据进行自训练。
- **域泛化性能**：不使用目标数据集任何数据，仅在独立无标注数据集 Holopix50k 上自训练，再测试目标数据集。
- **消融实验**：软过滤模块、MRPCF/IPCF 过滤器、EMA 更新策略、与已有过滤器及跨域方法对比。
- **可视化**：Middlebury 上的域内、域适应、域泛化结果可视化。

## 4. 资源与算力

- 文中明确使用 **PyTorch** 框架和 **NVIDIA A100 GPU**。
- 预训练：在 SceneFlow 上训练 200k steps，学习率 \(2\times10^{-4}\)。
- 自训练：学习率 \(1\times10^{-4}\)，使用 AdamW 优化器和 one-cycle 学习率调度。
- **未明确说明**：GPU 数量、总训练时长、单次实验耗时、显存占用等。
- 因此算力规模只能确认使用 A100，但无法从论文中准确量化具体资源消耗。

## 5. 实验数量与充分性

- 实验组数较多，覆盖：
  - 3 个主要 benchmark 的 leaderboard 对比。
  - 4 个目标数据集上的域适应实验。
  - 域泛化实验。
  - 多种迭代式基线模型上的自训练验证。
  - 软过滤、MRPCF、IPCF、EMA、已有过滤器、跨域方法等多组消融。
  - 多组定性可视化。
- **充分性**：
  - 场景覆盖较全面，涵盖域内、域适应、域泛化，且验证了方法对多种迭代式模型的通用性。
  - 消融实验能够支撑两个过滤器互补、软过滤优于硬过滤、EMA 有效的结论。
- **客观性与公平性**：
  - 域内实验遵循与 Selective-IGEV 相同训练流程，并提交 leaderboard，具有一定可比性。
  - 域适应/泛化实验明确区分是否使用目标域数据，设置较清晰。
  - 但部分对比方法结果来自原论文或 leaderboard，训练配置未必完全一致；消融主要在 Selective-IGEV 和 Middlebury 上进行，未在所有基线和所有数据集上重复消融。
  - 缺少统计显著性检验、多次运行方差、超参数敏感性系统分析、计算开销对比和失败案例分析。

## 6. 主要结论与发现

- 误差较大区域与多分辨率预测不一致、迭代后期预测振荡之间存在明显相关性，可作为伪标签可靠性评估依据。
- MRPCF 和 IPCF 单独使用均能提升性能，二者结合效果最佳，说明空间分辨率一致性与迭代稳定性具有互补性。
- 软过滤显著优于不筛选和硬阈值筛选；不筛选伪标签甚至会导致性能下降，说明错误伪标签累积问题严重。
- 所提方法可提升多种迭代式双目匹配模型，包括 RAFT-Stereo、CREStereo、Selective-IGEV。
- 在域内、域适应和域泛化场景中均取得提升；在 KITTI 2015、Middlebury、ETH3D leaderboard 上优于或进一步增强当前 SOTA。
- 与 DDE、LRC 等已有过滤器相比，面向迭代式模型设计的 MRPCF/IPCF 更有效。
- EMA 更新教师模型有效，但更新延迟过大或过小都会影响性能，存在合适区间。
- 与 Ada-Selective-IGEV、ZOLE-Selective-IGEV 等跨域方法相比，CST 在域适应和域泛化上表现更强，尤其域泛化优势明显。

## 7. 优点

- **问题定位新颖**：首次系统提出面向迭代式双目匹配的自训练框架，填补了现有 cost-volume 自训练方法难以适配迭代式模型的空白。
- **观察驱动设计**：以“大误差区域预测振荡更明显”为核心观察，方法动机清晰，两个过滤器分别对应空间分辨率和迭代时间维度。
- **软过滤机制合理**：避免二值硬筛选，既降低错误伪标签影响，又保留困难区域和低置信样本的训练价值。
- **不依赖代价体积**：可靠性评估基于预测一致性和迭代稳定性，适用于多种迭代式架构。
- **通用性较强**：在多个基线模型和多个数据集上验证，覆盖域内、域适应、域泛化三类场景。
- **实验较系统**：包含 leaderboard 对比、跨域对比、过滤器对比、EMA 消融和可视化，结论支撑较完整。
- **与现有跨域方法正交**：论文指出其自训练策略可与域适应/域泛化方法结合，具有扩展潜力。

## 8. 不足与局限

- **算力信息不完整**：仅说明使用 A100，未给出 GPU 数量、训练时长和计算成本，复现和效率评估受限。
- **超参数敏感性不足**：\(\varepsilon_1,\varepsilon_2,\tau_1,\tau_2\) 等关键参数固定，未系统分析其影响；EMA 仅做了部分延迟步数消融。
- **消融覆盖有限**：主要基于 Selective-IGEV 和 Middlebury 评估集，未在所有基线模型和所有数据集上完整消融。
- **对比公平性存在潜在差异**：部分对比方法结果来自原论文或 leaderboard，训练数据、增强策略和训练预算可能不完全一致。
- **缺少统计显著性分析**：未报告多次运行方差或置信区间，性能提升的稳定性难以量化。
- **应用限制**：自训练性能仍受初始教师模型能力和架构约束；若教师初始预测偏差较大，软过滤只能缓解而难以根本纠正。
- **真实场景覆盖仍有限**：虽使用 Middlebury、KITTI、ETH3D、Instereo2k、Holopix50k，但对极端光照、遮挡、动态场景、低纹理区域等复杂真实条件的系统分析仍不足。
- **计算开销未讨论**：多分辨率教师预测和迭代中间预测一致性计算会带来额外推理/训练开销，论文未量化其代价。

（完）
