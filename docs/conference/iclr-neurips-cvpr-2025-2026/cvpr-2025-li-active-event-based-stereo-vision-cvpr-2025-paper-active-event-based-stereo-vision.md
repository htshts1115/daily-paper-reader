---
title: Active Event-based Stereo Vision
title_zh: 主动事件相机立体视觉
authors: "Li, Jianing, Zhang, Yunjian, Han, Haiqian, Ji, Xiangyang"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Li_Active_Event-based_Stereo_Vision_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 轻量级主动事件立体匹配实现高速深度感知
tldr: 针对传统帧式主动立体系统在快速运动场景下难以高速深度感知的问题，本文提出主动事件立体视觉新范式，将双目事件相机与红外投影器结合。作者构建了原型系统及真实与合成数据集，并提出轻量级ActiveEventNet完成事件立体匹配。实验展示了该方案在高速场景下的深度感知能力，为事件相机立体视觉提供了新的问题设置、数据和匹配方法。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 传统帧式主动立体系统在快速运动场景下存在高速深度感知困难。
method: 构建双目事件相机与红外投影器原型系统，并提出轻量级ActiveEventNet立体匹配网络。
result: 发布大规模同步标注的真实与合成数据集，并展示高速深度感知能力。
conclusion: 为主动事件立体视觉提供了新范式、数据集和轻量匹配方法。
---

## Abstract
Conventional frame-based imaging for active stereo systems has encountered major challenges in fast-motion scenarios. However, how to design a novel paradigm for high-speed depth sensing still remains an open issue. In this paper, we propose a novel problem setting, namely active event-based stereo vision, which provides the first insight of integrating binocular event cameras and an infrared projector for high-speed depth sensing. Technically, we first build a stereo camera prototype system and present a real-world dataset with over 21.5k spatiotemporal synchronized labels at 15 Hz, while also creating a realistic synthetic dataset with stereo event streams and 23.8k synchronized labels at 20 Hz. Then, we propose ActiveEventNet, a lightweight yet effective active event-based stereo matching neural network that learns to generate high-quality dense disparity maps from stereo event streams with low latency. Experiments demonstrate that our ActiveEventNet outperforms state-of-the-art methods meanwhile significantly reducing computational complexity. Our solution offers superior depth sensing compared to conventional stereo cameras in high-speed scenes, while also achieving the inference speed of up to 150 FPS with our prototype. We believe that this novel paradigm will provide new insights into future depth sensing systems. Our project can be available at https://github.com/jianing-li/active_event_based_stereo.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究动机**：传统帧式主动立体视觉（双目相机 + 红外结构光）在高速运动场景中受限于帧率（如 Kinect V2 约 30 FPS、RealSense D435 约 90 FPS），容易产生运动模糊，难以满足无人机、敏捷机器人等高速深度感知需求。
- **现有事件立体视觉的不足**：事件相机具有微秒级时间分辨率和低延迟优势，但现有事件立体方法多为**被动立体**，依赖纹理特征匹配，在低纹理、低光照场景中性能下降；现有主动事件结构光系统多为**单目**，在远距离和环境光条件下精度有限。
- **数据与算法缺口**：缺乏“双目事件相机 + 红外结构光”的原型系统与带稠密深度标签的数据集；现有事件立体匹配网络往往通过复杂 3D/4D cost volume 追求精度，计算量大、推理慢，不适合资源受限设备。
- **整体含义**：论文首次提出“**主动事件立体视觉**”这一新问题设置，将双目事件相机与红外投影器结合，目标是实现高速、低延迟、低纹理/低光鲁棒的双目稠密深度感知，并提供原型系统、真实/合成数据集和轻量匹配网络。

## 2. 方法论

- **核心思想**：用红外 2D 图案投影增强场景纹理，使双目事件相机在静态或低光场景中也能产生动态事件；再用轻量级端到端网络从双目事件流中回归稠密视差图。
- **问题建模**：
  - 事件流生成可写为  
    \(S_l = G(W_l^t \cdot [I(t)+P(t)] + N)\)，  
    \(S_r = G(W_r^t \cdot [I(t)+P(t)] + N)\)，  
    其中 \(I(t)\) 为场景光强，\(P(t)\) 为红外激光强度，\(W_l^t/W_r^t\) 为左右视角投影变换，\(N\) 为噪声，\(G\) 为事件生成过程。
  - 立体匹配目标为 \(d_e = M_d(S_l, S_r, \theta)\)，通过最小化预测视差与真值视差的损失及正则项训练：  
    \(\hat{\theta} = \arg\min_\theta L_M(d_e, d_{gt}) + \lambda \Phi(\theta)\)。
- **ActiveEventNet 架构**：
  - **事件表示**：将连续事件流划分为时间 bin，转换为 event tensors / event images；实验也验证 voxel grids 和 E2VID 重建图像等表示。
  - **特征提取**：用 MobileNet v2 的 inverted residual、depthwise/pointwise 卷积替代标准卷积，降低计算量；公式上包括逐点卷积、深度卷积、逐点卷积和残差连接。
  - **动态交互 cost volume**：不采用简单拼接或相关运算，而是根据 BN 层的缩放因子 \(\gamma\) 判断通道重要性；当 \(\gamma < \theta_\gamma\)（文中 \(\theta_\gamma=10^{-2}\)）时，用另一视角对应通道特征进行动态替换/交互，再拼接左右交互特征构造 3D cost volume。
  - **编码器-解码器**：用轻量卷积层堆叠输出稠密视差图，并可输出 mask 增强可视化。
- **关键超参数**：最大视差设为 192；训练 50 epochs，Adam 优化器，学习率 \(10^{-3}\)，L1 损失。

## 3. 实验设计

- **数据集/场景**：
  - **真实数据集 Active-Event-Stereo**：自建原型系统，双目 DAVIS346（346×260）+ 850 nm 红外图案投影器 + RealSense D455（640×480）提供深度标签；85 个序列，21.5k 个 15 Hz 时空同步标签，划分为 14.6k 训练、3.6k 验证、3.3k 测试；覆盖室内外、正常光/低光、不同速度与距离。
  - **合成数据集 RealSense-Event-Sim**：用 RealSense D435 记录 119 段红外视频，经 V2E 模拟器转为事件流；23.8k 个 20 Hz 同步标签，划分为 16k/3.8k/4k。
- **Benchmark 与指标**：以自建真实/合成数据集为 benchmark；指标包括 EPE、RMSE、D1-all、>1px、>2px、>3px，以及参数量 #Params 和运行时间。
- **对比方法**：
  - 传统方法：SGM（输入为 E2VID 重建灰度图）。
  - 帧式立体网络：PSMNet、DeepPruner-Fast、AANet、Unimatch。
  - 事件立体方法：DDES。
  - 另比较三种事件表示：event images、voxel grids、重建图像。
- **实验类型**：
  - 真实数据集逐序列比较 RGB 帧与带结构光事件流（表 2）。
  - 真实数据集与 SOTA 方法定量比较（表 3）。
  - 合成数据集与 SOTA 方法定量比较（表 4）。
  - 消融：组件贡献（表 5）、MobileNet 放置位置（表 6）、cost volume 聚合策略（表 7）、结构光作用（表 8）。
  - 定性/场景实验：可视化对比（图 6）、极慢运动下结构光产生事件（图 7）、高速场景与 RealSense D455 对比（图 8）。

## 4. 资源与算力

- 文中明确使用 **NVIDIA 3090 GPU** 训练，所有网络训练 **50 epochs**，Adam 优化器，学习率 \(10^{-3}\)。
- **未明确说明**：GPU 数量、总训练时长、显存占用、单次训练成本、推理硬件功耗等。150 FPS 推理速度是在 NVIDIA 3090 上测得，并非嵌入式设备实测。

## 5. 实验数量与充分性

- **实验数量**：包含 2 个数据集上的主对比、真实集逐序列 RGB/事件对比、3 种事件表示对比、4 组消融实验，以及结构光、静态场景、高速场景的定性验证，定量表格约 7 组，另有可视化图。
- **充分性**：
  - 覆盖真实与合成数据、多指标、多类基线、组件消融和事件表示泛化，整体较充分。
  - 消融主要在真实数据集上完成；合成集主要用于主对比。
  - 高速场景对比以定性图为主，缺少高速真值下的定量误差。
  - 未报告多次运行的均值/方差、统计显著性，也未做跨数据集泛化或下游任务验证。
- **公平性**：
  - 作者尽量将事件流转换为不同表示以适配帧式网络，并比较 SGM、PSMNet、AANet、Unimatch、DDES 等，具有一定公平性。
  - 但不同方法的输入表示、训练细节和超参数未完全统一说明；真实标签来自 RealSense D455，在低光/高速下本身可能不可靠，影响评估客观性。
  - ActiveEventNet 在真实集 EPE 略逊于 Unimatch（1.995 vs 1.902），但速度显著更快；论文定位是精度-速度权衡，而非绝对精度全面领先。

## 6. 主要结论与发现

- 主动事件立体视觉在低纹理、低光和高速场景中优于传统帧式被动/主动立体方案；带结构光事件流在真实集平均 EPE、RMSE、D1-all 相比 RGB 帧分别降低约 0.243、0.274、0.076。
- ActiveEventNet 以 **2.23M 参数、6.5 ms 运行时间**取得与 SOTA 可比的精度；相比 Transformer 方法 Unimatch，推理速度约提升 12 倍，原型系统推理速度可达 **150 FPS**。
- 结构光作用显著：无结构光时 EPE 2.614、D1-all 0.197；有结构光时 EPE 1.993、D1-all 0.083，并能解决静态/极慢运动下被动事件相机几乎无事件的问题。
- MobileNet v2 模块带来近 6 倍推理加速，精度仅小幅下降；动态交互 cost volume 相比拼接和相关聚合明显提升精度。
- 在高速场景中，RealSense D455 受运动模糊影响明显，而事件+结构光原型能获得更高质量视差图。

## 7. 优点

- **新问题与新系统**：首次将双目事件相机与红外结构光结合，提出主动事件立体视觉范式，并搭建原型系统。
- **数据贡献**：同时发布真实和合成数据集，提供时空同步稠密深度标签，填补主动事件双目数据空白。
- **轻量高效**：ActiveEventNet 参数少、推理快，适合高速/资源受限场景；动态交互 cost volume 是较新颖的轻量相似性建模方式。
- **实验较全面**：多数据集、多指标、多基线、消融、事件表示泛化和结构光作用分析较完整。
- **应用价值明确**：在低光、低纹理、静态和高速场景中展示优势，并开源项目。

## 8. 不足与局限

- **真值频率与高速评估限制**：真实标签仅 15 Hz，远低于事件相机微秒级时间分辨率；高速场景缺少同步高速真值，主要依赖定性对比。
- **标签可靠性风险**：真实深度真值来自 RealSense D455，在低光、高速、运动模糊条件下可能不准确，可能影响训练和评估偏差。
- **合成数据真实性**：合成集由红外视频经 V2E 转换，并非真实主动结构光事件流，存在 sim-to-real gap。
- **精度并非全面最优**：在真实和合成集上 EPE 等指标略逊于 Unimatch 等重型模型，优势主要在轻量和速度。
- **应用限制**：红外投影器带来功耗、人眼安全、多设备干扰和标定复杂度问题；原型分辨率较低（346×260），最大视差 192 限制大视差/近距离场景；动态交互阈值固定。
- **实验覆盖不足**：未报告 GPU 数量、训练时长、功耗和嵌入式部署实测；缺少统计显著性、跨数据集泛化、长期稳定性及下游机器人任务验证。

（完）
