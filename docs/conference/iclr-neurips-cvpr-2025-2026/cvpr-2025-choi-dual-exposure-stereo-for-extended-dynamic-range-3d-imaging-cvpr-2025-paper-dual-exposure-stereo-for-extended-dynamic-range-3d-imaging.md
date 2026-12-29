---
title: Dual Exposure Stereo for Extended Dynamic Range 3D Imaging
title_zh: 双曝光立体视觉用于扩展动态范围3D成像
authors: "Choi, Juhyung, Kim, Jinnyeong, Choi, Seokjun, Lee, Jinwoo, Brucker, Samuel, Bijelic, Mario, Heide, Felix, Baek, Seung-Hwan"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Choi_Dual_Exposure_Stereo_for_Extended_Dynamic_Range_3D_Imaging_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 面向宽动态范围双曝光成像的立体深度网络
tldr: 相机动态范围有限，导致现有立体深度方法在过曝或欠曝场景精度下降。本文提出双曝光立体成像，自动调整并分离双目曝光以覆盖更宽动态范围，并设计运动感知的双曝光立体深度网络。实验表明该方法能在多样光照下实现更稳健的立体3D成像，扩展了立体深度在极端光照条件下的可用性。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
motivation: 相机动态范围有限，现有立体深度估计在过曝或欠曝等多样光照下精度易下降。
method: 提出自动双曝光控制，分离双目曝光以覆盖更宽动态范围，并构建运动感知双曝光立体深度网络。
result: 在双曝光立体图像上实现更宽动态范围，提升多样光照条件下立体3D成像的深度估计精度。
conclusion: 为高动态范围场景下的立体深度成像提供了有效的曝光控制与深度估计方案。
---

## Abstract
Achieving robust stereo 3D imaging under diverse illumination conditions is an important however challenging task, largely due to the limited dynamic ranges (DRs) of cameras, which are significantly smaller than real world DR. As a result, the accuracy of existing stereo depth estimation methods is often compromised by under- or over-exposed images.In this work, we introduce dual-exposure stereo for extended dynamic range 3D imaging. We develop automatic dual-exposure control method that adjusts the dual exposures, diverging them when the scene DR exceeds the camera DR, thereby providing information about broader DR. From the captured dual-exposure stereo images, we estimate depth by developing a motion-aware dual-exposure stereo depth network.To validate our proposed method, we develop a robot-vision system, collect real-world stereo video datasets, and generate a synthetic dataset. Our approach outperforms traditional exposure control and depth estimation methods.

---

## 论文详细总结（自动生成）

以下总结基于论文正文与图表信息，按要点展开。

## 1. 核心问题与整体含义

- **研究动机**：真实场景动态范围（DR）常远大于常规相机原生DR，导致立体图像出现过曝或欠曝区域；现有立体深度网络在这些区域匹配失败，深度精度显著下降。
- **现有方法不足**：
  - 自动曝光控制（AEC）通常逐帧处理，只能调整曝光，不能扩展相机原生DR；双目独立曝光还会破坏立体强度一致性。
  - 曝光包围可扩展有效DR，但多依赖预设长短曝光，不能自适应场景DR变化，采集时间和计算开销较大。
- **整体含义**：论文提出“双曝光立体”（dual-exposure stereo），将AEC与曝光包围结合，在交替帧上同步控制双目双曝光，并设计运动感知的双曝光立体深度网络，从而在不更换传感器的情况下扩展被动立体3D成像的有效DR。

## 2. 方法论

- **核心思想**：左右相机在同一帧使用相同曝光以保持立体一致性；相邻两帧使用不同曝光，分别覆盖亮区和暗区；通过自动双曝光控制（ADEC）动态决定双曝光是“发散”还是“收敛”，再由运动感知特征融合网络估计视差。
- **图像形成模型**：
  - 将曝光量转换为快门时间与增益，快门时间尽量长、增益尽量低以降低噪声；成像过程考虑光子收集、增益前/后噪声、裁剪和量化。
  - 该模型用于将24-bit/32-bit线性图像模拟为8-bit图像，说明方法可适用于任意位深相机。
- **自动双曝光控制（ADEC）**：
  - 使用左相机双曝光图像的强度直方图，计算直方图偏度、欠曝像素比例和过曝像素比例（以5%和95%强度为阈值）。
  - 若任一帧的欠曝/过曝比例超过阈值，判定场景DR大于相机DR，则**发散双曝光**：根据欠曝和过曝比例调整两帧曝光，使一帧更亮、一帧更暗；并用最大曝光差阈值限制过度发散。
  - 若场景DR低于相机DR或不确定，则**向零偏度调整**：按偏度修正曝光，使双曝光收敛到相近值，以均衡覆盖场景DR。
  - 左右相机同步设置双曝光，保持立体图像强度一致性。
- **双曝光立体视差估计**：
  - 对每个相机的两帧双曝光图像提取特征，并用预训练光流网络估计帧间运动，将第二帧特征和权重图 warp 到第一帧。
  - 使用基于强度的梯形权重函数，偏好曝光良好的像素，对两帧特征进行加权融合。
  - 用融合后的左右特征构建相关体积，并进行多尺度特征融合，最后用RAFT-Stereo类网络微调估计视差。
  - 关键点：不是图像级融合或视差级融合，而是**运动补偿后的特征级融合**。

## 3. 实验设计

- **数据集/场景**：
  - **真实数据集**：自建机器人视觉系统，双目RGB相机（LUCID Triton 5.4MP）+ LiDAR（Ouster OS-1），基线110 mm，测距至60 m；采集33个场景、7432帧、1440×928分辨率；包含室内41%、室外32%、室内低光14%、室外低光13%。LiDAR点云投影到左相机作为稀疏伪真值深度。
  - **合成数据集**：CARLA渲染，32-bit图像模拟8-bit；1000个训练视频（每个20帧）、200个测试视频（每个100帧）；覆盖白天、黄昏、夜晚，以及夜间远光灯、强反射、隧道出口等突变DR场景；提供密集真值视差。
- **Benchmark与指标**：
  - 合成数据用密集真值视差，指标为视差MAE（px）；真实数据用LiDAR伪真值深度，指标为深度MAE（m）；另比较曝光控制模块FPS和DR扩展率。
  - 属于自建数据集评估，非公开统一benchmark。
- **对比方法**：
  - AverageAE（ARM Mali-C71）、GradientAE、NeuralAE三种单曝光AEC方法；均使用RAFT-Stereo作为深度网络，并端到端微调AEC模块和立体网络。
- **主要结果**：
  - 表1：合成视差MAE为Ours 1.3837，NeuralAE 1.7198，AverageAE 2.2958，GradientAE 2.4680；真实深度MAE为Ours 1.6518 m，NeuralAE 1.7565 m，GradientAE 2.6677 m，AverageAE 2.7089 m。
  - 曝光控制FPS：Ours 124.58，AverageAE 616.27，GradientAE 42.10，NeuralAE 0.25；该FPS仅统计曝光控制模块。
  - 图7显示DR扩展率约160%时仍保持较高深度精度，而其他AEC方法不能有效扩展DR。
- **消融实验**：
  - 替换立体backbone（RAFT-Stereo与更新模型）验证一致性；
  - 比较曝光级融合、视差级融合和特征级融合；
  - 去除运动补偿；
  - 分别去除ADEC、加权融合、运动补偿等模块。
  - 结论：特征级融合最优，运动补偿显著降低误差，各模块均有贡献。

## 4. 资源与算力

- 正文**未明确报告**GPU型号、数量、训练时长、显存、随机种子或训练成本。
- 仅报告了曝光控制模块的FPS，未报告完整深度网络推理FPS。
- 因此无法从论文正文评估训练算力与复现成本，这是信息缺口。

## 5. 实验数量与充分性

- **实验数量**：约包括主对比实验（2个数据集×4种方法）、DR扩展率与精度权衡实验、消融实验（backbone、融合策略、运动补偿、模块分析）、2组定性对比和扩展DR示例，整体约5类实验、多组配置。
- **充分性**：
  - 覆盖合成与真实、室内外、低光、夜间高光/反射/隧道等场景，场景多样性较好。
  - 消融较完整，能支撑特征级融合和运动补偿的必要性。
- **客观性与公平性**：
  - 对比方法使用相同立体backbone并端到端微调，指标明确，公平性较好。
  - 但真实真值为LiDAR投影的稀疏伪真值，可能存在外参、同步和稀疏覆盖偏差；未报告误差棒、置信区间或统计显著性；对比基线仅限AEC类方法，未与HDR立体、多曝光HDR重建、事件相机等直接比较；FPS口径仅含曝光模块，实时性结论需谨慎。

## 6. 主要结论与发现

- ADEC能够根据场景DR自动发散或收敛双曝光，在保持双目强度一致性的同时扩展有效DR。
- 运动感知的双曝光特征融合可同时利用亮区和暗区信息，显著优于单曝光AEC方法。
- 在DR扩展率约160%时仍能保持较高深度精度；其他AEC方法无法扩展DR，深度误差较大。
- 特征级融合优于曝光级和视差级融合；运动补偿是避免帧间运动导致深度错误的关键。
- 曝光控制模块可超过120 FPS，具备实时应用潜力；方法可适用于任意位深相机。

## 7. 优点

- **方法创新**：将AEC与曝光包围结合，双曝光不是固定预设，而是根据直方图统计自适应发散/收敛。
- **双目一致性**：左右相机同步双曝光，避免独立曝光破坏立体匹配。
- **融合策略合理**：在特征级进行运动补偿加权融合，优于图像级或视差级融合。
- **数据贡献**：构建真实机器人双目+LiDAR视频数据集和CARLA合成数据集，覆盖多种光照与DR突变场景。
- **实验较扎实**：包含定量对比、DR扩展率分析、定性结果和多组消融。
- **实时性较好**：曝光控制模块超过120 FPS，适合机器人/自动驾驶等在线场景。

## 8. 不足与局限

- **真值限制**：真实数据依赖LiDAR投影稀疏伪真值，低光、反射等场景LiDAR可能失效，评估覆盖和偏差风险存在。
- **对比范围有限**：仅对比单曝光AEC方法，未直接对比多曝光HDR立体、HDR重建、事件相机等方案。
- **运动假设限制**：依赖光流补偿交替帧运动；快速运动、遮挡、大曝光差或光流失败时可能产生伪影。
- **曝光差受限**：最大曝光差阈值可防止不稳定，但也可能限制极端DR场景的扩展能力。
- **算力信息缺失**：未报告训练GPU、时长和完整网络推理速度，复现与部署成本不明确。
- **统计严谨性不足**：未报告多次运行方差、误差棒或显著性检验；固定阈值和权重参数可能对场景分布敏感。
- **应用限制**：需要双目同步双曝光控制；极端天气（雾、雨、雪）和光子匮乏场景仅作为展望，未实验验证；合成到真实存在域差距。

（完）
