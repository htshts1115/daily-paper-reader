---
title: Improved Monocular Depth Prediction Using Distance Transform Over Pre-semantic Contours with Self-supervised Neural Networks
title_zh: 利用预语义轮廓上的距离变换与自监督神经网络改进单目深度预测
authors: "Hariat, Marwane, Manzanera, Antoine, Filliat, David"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Hariat_Improved_Monocular_Depth_Prediction_Using_Distance_Transform_Over_Pre-semantic_Contours_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 轮廓距离变换改善低纹理区域深度预测
tldr: 自监督单目深度估计在低纹理区域因光度损失存在歧义而难以准确预测深度。本文提出对预语义轮廓施加距离变换以增强空间信息，在均匀区域提升判别性。方法联合估计预语义轮廓、深度与自运动，并据此构造更有效的输入图像与损失函数。实验表明该技术改善了低纹理区域的深度预测质量，为自监督深度估计提供了简单有效的输入增强思路。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1808, \"height\": 447}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1804, \"height\": 518}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1815, \"height\": 868}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 766, \"height\": 486}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 861, \"height\": 824}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 861, \"height\": 285}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 861, \"height\": 258}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 844, \"height\": 236}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-hariat-improved-monocular-depth-prediction-using-distance-transform-over-pre-semantic-contours-cvpr-2025-paper/table-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 855, \"height\": 225}]"
motivation: 自监督单目深度估计在低纹理区域受光度损失歧义影响，深度预测不可靠。
method: 对预语义轮廓施加距离变换生成增强输入图像，并联合估计轮廓、深度与自运动。
result: 摘要未列出量化指标，但方法在低纹理区域提升了空间判别力与损失函数有效性。
conclusion: 为自监督深度估计提供了一种基于轮廓距离变换的输入增强手段。
---

## Abstract
Monocular depth estimation (MDE) with self-supervised training approaches struggles in low-texture areas, where photometric losses may lead to ambiguous depth predictions. To address this, we propose a novel technique that enhances spatial information by applying a distance transform over pre-semantic contours, augmenting discriminative power in low texture regions. Our approach jointly estimates pre-semantic contours, depth and ego-motion. The pre-semantic contours are leveraged to produce new input images, with variance augmented by the distance transform in uniform areas. This approach results in more effective loss functions, enhancing the training process for depth and ego-motion. We demonstrate theoretically that the distance transform is the optimal variance-augmenting technique in this context. Through extensive experiments on KITTI and Cityscapes, our model demonstrates robust performance, surpassing conventional self-supervised methods in MDE.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：自监督单目深度估计（MDE）通常基于结构从运动框架，利用深度和相机自运动将当前帧重投影到下一帧，并以光度损失（颜色差异 + SSIM）作为监督信号。
- **核心问题**：光度损失在**低纹理/均匀区域**缺乏判别力，多个像素候选可能产生相近的低损失值，导致对应关系歧义，使深度与自运动学习成为病态优化问题。
- **关键约束**：增加方差时必须尽量满足**恒常性假设**，即当前帧中引入的变化应在下一帧中一致复现，否则会破坏重投影监督。
- **整体含义**：论文提出对**预语义轮廓**计算**距离变换**，构造“方差增强图像”，在低纹理区域引入空间变化且保持帧间一致性，从而改善自监督深度与自运动学习。作者同时给出理论论证，说明距离变换是在恒常性约束下增加方差的最优方式之一。

## 2. 方法论：核心思想与关键技术细节

- **总体框架**：联合估计三个模块：深度网络 \(D_\theta\)、自运动网络 \(T_\alpha\)、边缘/预语义轮廓网络 \(E_\delta\)。深度与边缘网络共享 ResNet 编码器，自运动网络输出 6-DoF 位姿。
- **预语义轮廓估计**：
  - 边缘网络输出 \([0,1]\) 的边缘概率图。
  - 伪标签来自深度和表面法线的**拉普拉斯零交叉**：检测深度/法线二阶变化过零位置，经 \(3\times3\) 膨胀后乘以梯度幅值。
  - 深度梯度做归一化以避免大深度值偏置；法线梯度用 \(1-\langle N(p+\Delta),N(p)\rangle\) 的点积形式替代噪声较大的常规梯度。
  - 使用加权边缘损失、对比式 BCE 损失（阈值 0.5 生成伪二值标签）以及 \(E(p)^2\) 正则防止平凡解。
- **轮廓后处理**：对边缘网络输出进行滞后阈值、非极大值抑制、形态学闭运算、轮廓过滤和轮廓闭合，得到细的预语义轮廓 \(\hat C(I)\)。
- **距离变换与方差增强图像**：
  - 对轮廓图计算距离变换 \(\delta_I(p)=\min_{x\in \hat C(I)}\|x-p\|\)，即每个像素到最近轮廓的距离。
  - 将距离变换图与原始 RGB 图像拼接，形成“方差增强图像”，用于重投影重建。
  - 原图重建使用颜色 + SSIM 的 \(\Psi\) 损失；距离变换图重建使用 \(L_1\) 损失。
- **深度网络损失**：最终深度监督为 \(L_{\text{depth}}=L_{\text{dist}}+L_{\text{photo}}+L_s\)，其中 \(L_s\) 为新的边缘感知平滑损失。
- **新平滑损失**：
  - \(L_{s1}\) 鼓励语义实例内部深度平滑；
  - \(L_{s2}\) 抑制边界处扩散并促进显著深度跳变；
  - 边缘网络与深度网络互相受益：深度监督边缘，边缘增强深度平滑与边界。
- **距离变换的扩展**：
  - 可对距离变换施加一维函数 \(g\circ\delta_I\) 后计算 \(L_1\) 重建损失。
  - 进一步将距离变换映射到 \(n\) 维随机游走表示 \(RW_n\)，以在保持恒常性的同时增加方差；实验显示 \(n=3\) 最佳。
  - 维度 \(n\) 调节 \(L_{\text{dist}}\) 与 \(L_{\text{photo}}\) 的权衡：\(n\) 越大，越强调人工引入的结构。
- **理论支撑**：
  - 距离变换在 Eikonal 约束 \(\|\nabla f\|=1\) 下，是在凸光滑形状内、仿射变换不变条件下最大化方差的唯一解（至同构）。
  - 基于距离变换构造的损失对预测位置具有 \(\alpha\)-Lipschitz、\(\beta\)-smooth 性质，加入正则后可强凸，从而带来更好的收敛与稳定性。
  - 作者指出 SSIM + 颜色损失在严格条件下也可能满足类似性质，但其常数依赖形状大小，可能超出界限。

## 3. 实验设计

- **数据集与场景**：
  - **KITTI**：驾驶场景，39,810 训练图像、697 测试图像，采用标准划分与 Zhou 等评估协议。
  - **Cityscapes**：城市动态场景，22,973 训练图像、1,525 测试图像；另用 500 验证帧评估轮廓。
  - **Waymo**：大规模驾驶数据，采样 100,000 图像对/1,000 序列训练，1,500 对/150 序列评估。
  - **NYUv2**：室内 RGB-D，302 训练、33 验证、654 测试，输入缩放至 \(320\times256\)。
  - **ScanNet**：室内零样本评估，输入缩放至 \(320\times256\)。
- **Benchmark 与指标**：
  - 深度：Abs Rel、Sq Rel、RMSE、RMSE log、\(\delta_1,\delta_2,\delta_3\)。
  - 轮廓：ODS、OIS、AP。
  - 恒常性：在 KITTI MOTS 上跟踪实例中心像素，计算归一化时间方差。
- **对比方法**：
  - 室外：Monodepth2、Guizilini 等、Shu 等、MonoViT、HR-Depth、RA-Depth、DIFFNet、Lego、Struct2Depth、LearnK、Li 等、CoopNet、GLNet 等。
  - 室内：MonoIndoor++、IndoorDepth。
  - 表 1 分块比较：同 ResNet-50 骨干、ViT 骨干、无架构限制、Lego 增强版；部分方法标记使用现成语义算法或作者复现。
- **消融与验证**：
  - 表 4 消融 \(RW_3\)、\(L_{\text{dist}}\)、\(L_s\)、边缘网络 \(E_\theta\)。
  - 表 5 消融轮廓伪标签、\(L_s\)、对比损失 \(L_c\)。
  - 定性比较薄物体、运动物体、大物体平滑问题、纹理区域。
  - 附录报告光流与里程计结果、函数族与随机游走维度分析等。

## 4. 资源与算力

- 文中明确说明：使用 **单张 NVIDIA RTX A5000 GPU**，PyTorch 实现，Adam 优化器，训练 **30 epochs**，batch size 4，初始学习率 \(10^{-4}\)，20 epoch 后降至 \(10^{-5}\)，训练约 **12 小时**。
- 未明确说明总实验轮次、全部实验累计 GPU 时长、推理时延、参数量或能耗。
- 输入分辨率通常为 \(256\times832\)，深度与边缘网络共享 ResNet-50 编码器，编码器使用 ImageNet 预训练权重。

## 5. 实验数量与充分性

- **实验规模**：覆盖 5 个数据集、室内外域内与跨域评估、5 张主要表格、多组定性比较、轮廓评估、恒常性验证，以及附录中的光流/里程计和函数族分析，整体较充分。
- **消融设计**：表 4 逐步加入 \(RW_3\)、\(L_{\text{dist}}\)、\(L_s\)、\(E_\theta\)，表 5 逐步加入伪标签、\(L_s\)、\(L_c\)，能较清晰定位各组件贡献。
- **公平性**：
  - 同 ResNet-50 骨干比较较公平；表 1 分块区分架构与额外输入条件。
  - 部分对比方法使用现成语义算法或不同骨干，作者用标记区分；Ours+DinoV2 属于无架构限制比较，不应与同骨干结果直接等同。
  - Lego* 为增强复现版，并额外加入 \(L_{\text{dist}}\) 做对照，有助于说明轮廓质量的重要性。
- **局限**：未报告多次运行的均值/方差或统计显著性；部分关键分析依赖附录；超参数经网格搜索调优，存在验证集过拟合风险；跨域评估以室内 NYUv2→ScanNet 和 Cityscapes→KITTI 为主，覆盖仍有限。

## 6. 主要结论与发现

- 距离变换作为方差增强手段，在理论上满足恒常性约束下的最大方差性质，并带来更好的损失收敛性质。
- 在 KITTI 上，Ours（R50）Abs Rel 为 0.104、RMSE 为 4.453、\(\delta_1\) 为 0.885，优于同骨干 Monodepth2、Guizilini 等和 Shu 等；Ours+MonoViT 达 0.092，Ours+DinoV2 达 0.082。
- 在 Cityscapes 上，Ours 为 0.115，优于 CoopNet 的 0.121；Cityscapes→KITTI 跨域为 0.116，优于 CoopNet 的 0.125。
- 在 Waymo 域内为 0.125，优于 LearnK 的 0.157；NYUv2 域内为 0.115，优于 IndoorDepth 的 0.126；NYUv2→ScanNet 零样本为 0.127，优于 MonoIndoor++ 的 0.138。
- 轮廓评估中 ODS/OIS/AP 为 0.762/0.789/0.770，显著优于 Lego 的 0.710/0.731/0.729。
- 消融显示 \(L_{\text{dist}}\) 带来决定性提升，\(RW_3\)、\(L_s\)、边缘网络均进一步改善深度指标。
- 恒常性验证显示，距离变换的归一化时间方差低于 ResNet-50 各层特征，说明其帧间一致性更好。
- 定性结果显示方法在薄物体、运动物体、大物体平滑和纹理区域均更清晰、噪声更少。

## 7. 优点

- **理论 + 实验结合**：给出距离变换在恒常性约束下最大化方差的理论证明，并用 toy experiment 与真实数据验证。
- **方法简洁且可插拔**：距离变换作为额外重建目标，可兼容不同深度网络架构和输入尺寸。
- **自监督预语义轮廓**：不依赖现成语义分割，联合学习轮廓、深度和自运动，并设计新的伪标签与损失。
- **多数据集验证**：覆盖 KITTI、Cityscapes、Waymo、NYUv2、ScanNet，包含域内、跨域和零样本评估。
- **消融清晰**：逐步验证 \(L_{\text{dist}}\)、随机游走编码、平滑损失和边缘网络的作用。
- **恒常性验证有针对性**：直接比较距离变换与深度特征的帧间时间方差，回应核心假设。
- **轮廓质量提升明显**：轮廓指标显著优于 Lego，并说明轮廓质量对深度提升的重要性。

## 8. 不足与局限

- **理论假设理想化**：定理基于凸、光滑边界形状和仿射变换，真实场景存在非凸物体、遮挡、动态物体和非刚性变化，理论保证不能直接覆盖所有情况。
- **依赖预语义轮廓质量**：轮廓漏检或误检会直接影响距离变换和方差增强效果；后处理包含滞后阈值、非极大抑制、形态学操作等多个手工步骤，鲁棒性和部署复杂度需进一步评估。
- **伪标签循环偏差风险**：边缘伪标签由深度和法线导出，深度又受边缘监督，存在误差耦合与循环强化风险。
- **动态与遮挡处理依赖外部模块**：运动物体主要借助 CoopNet 的光流机制处理，方法本身未完全解决动态场景和遮挡问题。
- **计算与实时性未充分量化**：未报告推理时延、参数量、距离变换与随机游走映射的额外开销；后处理是否 GPU 友好也未充分说明。
- **实验统计与覆盖有限**：未报告多次运行方差或显著性检验；驾驶场景占主导，室内和零样本覆盖仍有限；部分关键结果和函数族分析位于附录。
- **超参数与权衡**：随机游走维度 \(n=3\)、损失权重等需调参；\(L_{\text{dist}}\) 与 \(L_{\text{photo}}\) 的权衡可能随数据集变化。
- **应用限制**：需要连续帧和相机运动，不适用于单图或静态相机；实时部署、极端天气/夜间、尺度模糊等仍待进一步验证。

（完）
