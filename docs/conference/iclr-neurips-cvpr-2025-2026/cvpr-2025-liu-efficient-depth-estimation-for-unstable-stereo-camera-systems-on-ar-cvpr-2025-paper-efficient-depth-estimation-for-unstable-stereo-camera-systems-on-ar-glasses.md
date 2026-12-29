---
title: Efficient Depth Estimation for Unstable Stereo Camera Systems on AR Glasses
title_zh: 面向AR眼镜不稳定双目相机系统的高效深度估计
authors: "Liu, Yongfan, Kwon, Hyoukjun"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_Efficient_Depth_Estimation_for_Unstable_Stereo_Camera_Systems_on_AR_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 9.0
evidence: 以单应矩阵预测网络去除校正步骤并鲁棒处理未校正图像
tldr: 增强现实眼镜要求低延迟的双目深度估计，但传统流程中的校正预处理与代价体计算耗时甚至超过神经网络本身。本文针对硬件加速设计替代方案：用带校正位置编码的单应矩阵预测网络直接省去校正步骤并提升对未校正图像的鲁棒性，同时以分组逐点操作替代代价体计算。该方案兼顾低延迟与对不稳定双目系统的适应性，为实时移动端双目深度提供了可行路径。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 732, \"height\": 224}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 867, \"height\": 203}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 414, \"height\": 318}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 628, \"height\": 310}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 817, \"height\": 427}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 1782, \"height\": 532}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-007.webp\", \"caption\": \"\", \"page\": 0, \"index\": 7, \"width\": 642, \"height\": 535}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-008.webp\", \"caption\": \"\", \"page\": 0, \"index\": 8, \"width\": 1780, \"height\": 555}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/fig-009.webp\", \"caption\": \"\", \"page\": 0, \"index\": 9, \"width\": 759, \"height\": 685}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 877, \"height\": 841}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1807, \"height\": 204}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1808, \"height\": 227}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 874, \"height\": 162}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 1197, \"height\": 193}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-liu-efficient-depth-estimation-for-unstable-stereo-camera-systems-on-ar-cvpr-2025-paper/table-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 590, \"height\": 171}]"
motivation: AR眼镜需要实时低延迟的双目深度估计，但传统校正预处理与非机器学习的代价体计算耗时过高，成为实时处理的瓶颈。
method: 引入带校正位置编码的单应矩阵预测网络以省去显式校正步骤并增强对未校正图像的鲁棒性，同时用分组逐点操作替代代价体计算以适配GPU和NPU加速。
result: "'摘要强调该方案在保持低延迟的同时提升了对未校正图像的鲁棒性；具体实验指标未在给定摘要中列出。"
conclusion: 通过去除显式校正并重构代价体计算方式，实现了适配移动硬件的高效、抗未校正误差的双目深度估计流程。
---

## Abstract
Stereo depth estimation is a fundamental component in augmented reality (AR), which requires low latency for real-time processing. However, preprocessing such as rectification and non-ML computations such as cost volume require significant amount of latency exceeding that of an ML model itself, which hinders the real-time processing required by AR. Therefore, we develop alternative approaches to the rectification and cost volume that consider ML acceleration (GPU and NPUs) in recent hardware. For pre-processing, we eliminate it by introducing homography matrix prediction network with a rectification positional encoding (RPE), which delivers both low latency and robustness to unrectified images. For cost volume, we replace it with a group-pointwise convolution-based operator and approximation of cosine similarity based on layernorm and dot product. Based on our approaches, we develop MultiHeadDepth (replacing cost volume) and HomoDepth (MultiHeadDepth + removing pre-processing) models. MultiHeadDepth provides 11.8-30.3% improvements in accuracy and 22.9-25.2% reduction in latency compared to a state-of-the-art depth estimation model for AR glasses from industry. HomoDepth, which can directly process unrectified images, reduces the end-to-end latency by 44.5%. We also introduce a multi-task learning method to handle misaligned stereo inputs on HomoDepth, which reduces the AbsRel error by 10.0-24.3%. The overall results demonstrate the efficacy of our approaches, which not only reduce the inference latency but also improve the model performance. Our code is available at https://github.com/UCI-ISA-Lab/MultiHeadDepth-HomoDepth

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：双目深度估计是 AR/VR 的基础模块，服务于新视角渲染、遮挡推理、AR 物体放置与世界锁定、尺度估计等下游任务。AR 眼镜算力受限且要求实时低延迟，通常希望设备端延迟低于 100 ms。
- **核心问题**：传统双目深度流程中，**校正预处理**与**非 ML 的代价体计算**占据大量延迟，甚至超过神经网络本身。论文以 SOTA 模型 ARGOS 为例指出：预处理约占总延迟 **30.2%**，代价体约占 **29.3%**。
- **AR 场景特殊性**：AR 眼镜双目相机安装在镜框两侧，软材料导致镜框弯曲可能超过 **10°**，且受头型、温度影响，外参不稳定；若外参未知，在线求解外参并处理图像可能带来 **200–2000 ms** 延迟。已有快速在线校正仍有 **15%–23%** 失败概率。
- **整体含义**：论文不单纯追求更大模型，而是从**系统级延迟瓶颈**出发，用硬件友好的神经网络算子替代传统预处理与代价体，使双目深度估计同时获得更低延迟和更高精度，并适应未校正、外参动态变化的 AR 眼镜双目系统。

## 2. 方法论

### 2.1 总体思路

- 提出两个互补模型：
  - **MultiHeadDepth**：替换传统代价体，优化非 ML 计算延迟。
  - **HomoDepth**：在 MultiHeadDepth 基础上增加单应矩阵预测头与校正位置编码，直接处理未校正图像，去除显式校正预处理。
- 方法具有互补性，可迁移到其他含代价体或在线校正的双目深度模型。

### 2.2 代价体优化：LND 近似余弦相似度

- 传统代价体需计算余弦相似度：
  \[
  D_{\cos}(a,b)=\frac{a\cdot b}{|a||b|}
  \]
  其中分母需逐像素计算范数并除法，对高度优化的矩阵乘硬件不友好。
- 论文提出 **LND（LayerNorm + Dot product）**：
  - 用 **2D LayerNorm** 对左右特征逐像素归一化，替代逐向量范数归一化；
  - 保留点积作为相似度分子；
  - 在 LND 后增加可学习权重层，以调整相似度近似；
  - LayerNorm 还可作为“缓冲区”，融合位置编码等额外信息。
- 该近似显著减少昂贵归一化计算，同时保持余弦相似度的归一化效果。

### 2.3 多头代价体

- 将输入通道分成多个 head，在每个 head 内做分组点积，再通过 pointwise convolution 聚合，形成 **group-pointwise convolution** 形式的硬件友好算子。
- 算法流程：
  1. 对左右特征分别做 LayerNorm；
  2. 对右特征按视差偏移执行 roll；
  3. 将通道均分为若干 head；
  4. 每个 head 内计算左右切片点积，得到相似度；
  5. 对相似度做 pointwise convolution，生成代价体。
- 优点：降低计算复杂度；用高度优化的分组逐点卷积替代余弦相似度；多头结构提供更多感知，可能提升精度。

### 2.4 HomoDepth：单应矩阵预测与 RPE

- 从投影关系出发：
  \[
  q_l=\frac{1}{d_l}K_lM_lQ,\quad q_r=\frac{1}{d_r}K_rM_rQ
  \]
  合并得：
  \[
  q_r=\frac{d_l}{d_r}H_{l\to r}q_l
  \]
  其中 \(H_{l\to r}\) 为平面单应矩阵。论文利用 \(d_l/d_r\approx 1\) 的近似，认为单应矩阵可近似表示双目图像平面位置关系。
- **单应估计头**：设计 CNN 单应矩阵预测头，与深度估计共享编码器；训练时使用多任务学习，推理时将预测的单应矩阵送入所有多头代价体。
- **2D 校正位置编码 RPE**：
  - 定义 2D 位置编码 \(PE(q)\)，使用不同频率的正弦/余弦函数编码像素坐标 \((x,y)\)；
  - 对右图位置编码使用单应变换：
    \[
    RPE(q_r):=PE(H_{l\to r}q_l)
    \]
  - 将 RPE 加到 LayerNorm 输出上，使代价体同时利用**语义相似性**与**位置相似性**；
  - 与显式单应校正相比，RPE 不引入校正后图像边缘信息损失。
- **训练/推理结构**：
  - 共享编码器 + 深度估计头 + 单应估计头；
  - 训练阶段 FC 块与多头代价体断开，分别输入 RGB 双目图像与单应矩阵，输出深度与单应矩阵；
  - 推理阶段预测单应矩阵并传入所有多头代价体，内部计算 RPE。

### 2.5 多任务损失

- 深度损失沿用 ARGOS 的多尺度 SmoothL1 损失：
  \[
  L_D(y,\hat y)=SL_1(y,\hat y)+\sum_{l=0}^{4}SL_1(\nabla y_l,\nabla \hat y_l)
  \]
- 单应损失采用加权 Frobenius 范数：
  \[
  L_H(y,\hat y)=\|w(y)-w(\hat y)\|_F
  \]
  通过权重矩阵对单应矩阵中较小元素加权，默认 \(w=50\)，使各元素在损失中更可感知。
- 使用同方差不确定性联合优化：
  \[
  L=\frac{L_H}{2\sigma_H^2}+\frac{L_D}{2\sigma_D^2}+\log \sigma_H\sigma_D
  \]
  其中 \(\sigma_H,\sigma_D\) 为可训练不确定性参数。

## 3. 实验设计

### 3.1 数据集与场景

- **SceneFlow**：合成双目数据，已校正，基线 1 m，用于训练/测试。
- **ADT（Aria Digital Twin）**：Meta Aria AR 眼镜采集的真实 RGB 与灰度鱼眼图像，已校正；论文从 236 个场景中选取 **145 个不含人的场景**，并先做标定，将灰度图复制到三通道。
- **DTU Robot Image Dataset**：机器人臂多视角数据，相邻帧构成双目对，**未校正**，基线约 10 cm，接近 AR 眼镜；利用外参计算单应矩阵作为 HomoDepth 的单应监督。
- **Middlebury 2014**：按 ARGOS 实践，用 SceneFlow 训练并在 Middlebury 测试。
- **自建压力测试**：
  - **DTU df**：缩放裁剪模拟动态焦距 + 动态相对位置；
  - **Sceneflow persp**：透视变换模拟眼镜弯曲导致的相机错位。

### 3.2 指标与对比方法

- 指标：**AbsRel、D1、RMSE**，均为越低越好。
- 对比模型：MobileStereoNet-2D、MobileStereoNet-3D、DynamicStereo、ARGOS、Selective-Stereo，以及论文的 MultiHeadDepth、HomoDepth。
- 量化实验：使用 Qualcomm AIMET 做 INT8 后训练量化。
- 延迟平台：
  - 笔记本：Intel Core i7-12700H CPU + NVIDIA GeForce RTX 3070 Ti Laptop GPU；
  - 边缘设备：NVIDIA Jetson Orin Nano；
  - 手机：Snapdragon 8+ Gen 1，使用 SNPE 编译并通过 ADB 执行。

### 3.3 主要实验组

- 多数据集精度对比：SceneFlow、Middlebury、ADT、DTU。
- 量化模型精度与延迟对比。
- 有无预处理消融：ARGOS、PreP+ARGOS、PreP+MultiHeadDepth、HomoDepth，在 DTU、DTU df、Sceneflow persp 上比较。
- 边缘设备延迟对比：Orin Nano 与 Snapdragon 8+ Gen 1 的 CPU/GPU。
- 参数、FLOPs、延迟与精度综合比较。

## 4. 资源与算力

- 训练使用 **NVIDIA RTX 4090 24GB GPU**，PyTorch 实现。
- 输入图像统一 resize 到 **288×384×3**；batch size 为 **10**；Adam 优化器，无 scheduler；早期学习率 **1e-4**，之后以 **4e-4** 微调，选择最佳 epoch。
- 论文**未明确说明 GPU 数量、总训练时长、训练轮数、能耗与内存占用**。
- 推理评估使用上述笔记本、Jetson Orin Nano 和 Snapdragon 8+ Gen 1；量化使用 AIMET。

## 5. 实验数量与充分性

- 实验覆盖较广：
  - 表 2 对 6 个模型在 4 个数据集上比较 AbsRel/D1/RMSE；
  - 表 3 对 2 个模型做 INT8 量化并在 3 个数据集及 CPU/GPU 延迟上比较；
  - 表 4 对 4 种配置在 3 类错位/变焦场景上做预处理消融，并报告 CPU/GPU 延迟；
  - 表 5 对 3 个模型在 2 个边缘平台的 CPU/GPU 上测延迟；
  - 图 8 综合比较参数量、FLOPs、延迟与精度。
- **充分性**：覆盖合成与真实数据、已校正与未校正、固定/动态焦距、透视错位、量化、边缘设备，消融较完整，能支撑核心主张。
- **公平性注意点**：
  - ADT 仅选无人场景，且左右图像模态不同，灰度图复制通道；
  - DTU 用相邻帧构造双目对，与真实 AR 眼镜双目配置仍有差异；
  - Middlebury 采用 SceneFlow 训练后测试；
  - 边缘设备部署方式不同：Orin Nano 为 eager 模式，Snapdragon 使用 SNPE，延迟比较可能受部署实现影响；
  - 未报告多次运行方差、误差棒或统计显著性；
  - 部分对比模型并非专门为 AR 眼镜优化，比较需结合场景理解。

## 6. 主要结论与发现

- **MultiHeadDepth** 相比 ARGOS：
  - 精度提升 **11.8%–30.3%**；
  - 延迟降低 **22.9%–25.2%**；
  - 相比 Selective-Stereo，精度有竞争力，而 FLOPs 仅约其 **1.2%**。
- **HomoDepth** 可直接处理未校正图像：
  - 摘要报告端到端延迟降低 **44.5%**，正文另称约 **43%**；
  - 在需要预处理的错位场景中，相较预处理方案可减少约 **30%** 端到端延迟，并保持更高精度。
- 多任务学习处理错位双目输入，使 **AbsRel 降低 10.0%–24.3%**。
- INT8 量化后精度略降 **3.1%–14.7%**，延迟降低 **7.7%–43.4%**，MultiHeadDepth 仍全面优于 ARGOS。
- 边缘设备上论文模型总体延迟优于 ARGOS；HomoDepth 无需预处理，但并非所有平台、所有执行模式下都优于 MultiHeadDepth 或 ARGOS。
- RPE 能有效把单应矩阵中的相对位置信息转化为位置编码，使网络在未校正图像上仍能进行有效匹配。

## 7. 优点

- **系统级问题定位准确**：明确识别预处理与代价体是 AR 双目深度延迟的主要瓶颈，而非只优化网络主体。
- **硬件友好设计**：用 LayerNorm + 点积近似余弦相似度，用分组逐点卷积替代传统代价体，契合 GPU/NPU 的矩阵乘与卷积优化。
- **无需显式校正**：HomoDepth 通过单应预测头与 RPE 直接处理未校正图像，避免校正带来的信息损失和在线校正失败风险。
- **多任务共享编码器**：单应估计与深度估计共享编码器，额外开销较小。
- **RPE 设计有几何解释**：将单应变换嵌入位置编码，兼顾语义与位置相似性。
- **实验覆盖较全面**：包含真实 AR 数据集 ADT、未校正 DTU、动态焦距与透视错位压力测试、量化与边缘设备延迟。
- **可迁移性与开源**：方法可补充到其他双目深度模型，代码已开源。

## 8. 不足与局限

- **单应近似假设限制**：依赖 \(d_l/d_r\approx 1\)，适用于远场或近似平面场景；近景、大视差、非平面、动态物体场景下单应近似可能失效。
- **单应估计依赖监督**：训练需要单应矩阵真值；真实 AR 眼镜外参未知时，获取可靠单应监督并不容易。
- **未在真实 AR 眼镜上端到端部署**：延迟评估使用笔记本、Jetson 和手机作为代理平台，未直接在 Aria 等 AR 眼镜硬件上测量。
- **平台结果不完全一致**：HomoDepth 在 Snapdragon CPU 上延迟高于 ARGOS，说明其优势依赖平台与部署方式。
- **数据偏差风险**：ADT 仅选无人场景，忽略人体；左右图像模态不同并复制灰度通道；DTU 并非真实 AR 场景。
- **实验统计信息不足**：未报告训练时长、GPU 数量、能耗、内存、多次运行方差或显著性检验。
- **量化精度下降**：INT8 后精度下降最高达 14.7%，对精度敏感应用需进一步评估。
- **动态与复杂场景覆盖有限**：对运动、光照变化、遮挡、非刚性场景、极端镜框形变等实际 AR 复杂条件验证不足。
- **超参数敏感性未充分讨论**：如 RPE 频率 \(f=200\)、单应损失权重 \(w=50\)、多任务不确定性权重等对性能的影响缺少系统分析。

（完）
