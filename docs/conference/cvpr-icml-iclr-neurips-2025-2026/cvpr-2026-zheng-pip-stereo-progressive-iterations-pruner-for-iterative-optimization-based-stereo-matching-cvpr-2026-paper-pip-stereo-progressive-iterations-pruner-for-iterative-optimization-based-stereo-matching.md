---
title: "Pip-Stereo: Progressive Iterations Pruner for Iterative Optimization based Stereo Matching"
title_zh: Pip-Stereo：面向迭代优化立体匹配的渐进式迭代剪枝器
authors: "Zheng, Jintu, Liu, Qizhe, Xu, Huangxin, Chen, Zhuojie"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Zheng_Pip-Stereo_Progressive_Iterations_Pruner_for_Iterative_Optimization_based_Stereo_Matching_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 7.0
evidence: 剪枝冗余迭代以支持立体匹配的边缘端部署
tldr: 迭代式立体匹配精度高，但其对循环神经网络的依赖阻碍了边缘端部署。本文分析发现视差更新在空间上稀疏、时间上冗余，提出渐进式迭代剪枝策略将递归计算压缩为近似单次推理，并设计无需独立单目编码器的协同单目先验迁移框架与硬件感知的FlashGRU算子。实验表明该方法在保持精度的同时显著降低计算开销，使迭代立体匹配更易于在边缘设备实时运行。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 迭代立体匹配依赖循环网络，计算冗余严重，难以在边缘设备部署。
method: 提出渐进式迭代剪枝、协同单目先验迁移框架以及硬件感知的FlashGRU算子。
result: 将递归计算压缩为近似单次推理，在保持精度的同时显著降低计算开销。
conclusion: 为迭代式立体匹配的边缘端实时部署提供了高效可行的解决方案。
---

## Abstract
While iterative stereo matching achieves high accuracy, its dependence on Recurrent Neural Networks (RNN) hinders edge deployment, a challenge underexplored in existing researches. We analyze iterative refinement and reveal that disparity updates are spatially sparse and temporally redundant. First, we introduce a progressive iteration pruning strategy that suppresses redundant update steps, effectively collapsing the recursive computation into a near-single-pass inference. Second, we propose a collaborative monocular prior transfer framework that implicitly embeds depth priors without requiring a dedicated monocular encoder, thereby eliminating its associated computational burden. Third, we develop FlashGRU, a hardware-aware RNN operator leveraging structured sparsity and I/O-conscious design, achieving a 7.28xspeedup, 76.6% memory peak reduction and 80.9% global memory requests reduction over natvie ConvGRUs under 2K resolution. Our PipStereo enables real-time, high-fidelity stereo matching on edge hardware: it processes 320x640 frames in just 75ms on an NVIDIA Jetson Orin NX (FP16) and 19ms on RTX 4090, matching the accuracy of large iterative based models, and our generalization ability and accuracy far exceeds that of existing real-time methods.

---

## 论文详细总结（自动生成）

以下为基于论文文本的结构化总结：

## 1. 核心问题与整体含义

- **研究动机**：迭代优化式立体匹配（如 RAFT-Stereo、IGEV、Selective-IGEV、MonSter 等）精度高、泛化强，但依赖 ConvGRU/RNN 进行多轮视差细化，导致边缘端部署困难。
- **部署瓶颈**：论文指出两类问题：① 静态图含迭代循环，控制流复杂，阻碍算子融合，且 RNN 对量化噪声敏感；② 高分辨率下 RNN 隐藏状态频繁读写带来严重内存带宽压力。参数数或 FLOPs 等标量指标无法反映这些实际延迟与访存问题。
- **现有路线不足**：实时方法多通过去除 RNN、重设计特征提取或代价体正则化来提速，但跨域泛化和鲁棒性明显弱于迭代方法；简单截断迭代数或缩小 GRU 又会显著掉精度。
- **核心观察**：视差更新具有**空间稀疏性**和**时间冗余性**。在 Middlebury 上，IGEV 约第 10 次迭代后更新标志命中率稳定超过 0.99，RAFT-Stereo 约第 15 次后也超过 0.99；到 32 次迭代时更新像素不足全图 1%。
- **整体含义**：论文主张不必完整执行所有递归细化步骤，可通过“渐进剪枝 + 单目先验迁移 + 硬件感知稀疏 GRU”将迭代立体匹配压缩为近单次推理，在保持大型迭代模型精度的同时实现边缘实时部署。

## 2. 方法论

### 2.1 总体框架

- **两阶段训练策略**：
  1. **单目深度先验迁移学习（MPT）**：用预训练单目深度教师模型向学生立体匹配网络迁移深度先验，缓解病态区域歧义。
  2. **渐进迭代剪枝微调（PIP）**：将多步递归细化逐步压缩为少步甚至单步推理。
- **辅助加速算子 FlashGRU**：面向 GPU/NPU I/O 特性设计的结构化稀疏 RNN 算子，作为多迭代场景的补充加速方案。

### 2.2 Monocular Prior Transfer（MPT）

- **教师-学生框架**：教师采用 Depth-Anything-V2-L；学生使用轻量 RepViT block。教师与学生梯度协同更新，学生先进行早期 warm-up。
- **超网搜索分配块结构**：
  - 从 RepViT M2-3 backbone 初始化学生；
  - clone block，覆盖“有/无 channel squeeze excitation”两种变体和四个分辨率层级，扩展为 supernet；
  - warm-up 后用遗传算法做 layer-wise block arrangement search；
  -搜索集使用 Foundation Stereo Dataset（FSD）的约10%图像对。
- **特征对齐监督**：对学生与教师在多分辨率上下文特征、正则化网络产生的代价体嵌入等关键表示上施加 MSE loss。

###2.3 Progressive Iteration Pruner（PIP）

- **核心思想**：将多迭代 RNN（Mi-RNN）逐步剪枝为少迭代 RNN（Fi-RNN），每次将展开迭代数减半（如 T→T/2→T/4），仅微调 RNN/update block。
- **形式化流程**：
  1. Mi-RNN定义离散动力系统 \(z_{t+1}=F_\theta(z_t)\)，共 T=24/32步；
  2. Fi-RNN执行 \(S=T/r\)步（r=2），\(z_{s+1}=G_\phi(z_s)\)；
  3. Mi-RNN每 r步窗口的输出取平均作为块聚合输出 \(\bar d_s\)；
  4. Fi-RNN每步输出 \(d_s=\Psi(z_s)\)；
  5. **累计输出对齐损失 \(L_{cum}\)**：约束 Fi-RNN累计视差更新与 Mi-RNN块聚合累计输出一致；
  6. **最终视差损失 \(L_{final}\)**：约束 Fi-RNN最终输出接近 Mi-RNN最终输出；
  7. **隐藏状态匹配损失 \(L_{hid}\)**：约束粗网格上 Fi-RNN隐藏状态与 Mi-RNN对应时刻隐藏状态一致；
  8.总损失 \(L=L_{cum}+L_{final}+L_{hid}\)。
- **效果目标**：学习一个粗粒化算子 Gφ近似 Fθ的 r-fold composition，同时保留原轨迹的积分特性；可递归应用实现 T→T/2→T/4→…压缩。

###2.4 FlashGRU

- **设计目标**：针对高分辨率下 ConvGRU隐藏状态频繁写回 HBM/LPDDR造成的 memory-bound stall。
- **关键技术细节**：
  1.利用 Selective-IGEV中的 channel-spatial attention importance map选择候选更新区域，按阈值保留 top-k像素形成结构化稀疏；
  2.**多分辨率规则簿（rulebook）**：构建静态多级双向索引映射表，把不同分辨率层级的稀疏像素尽量连续打包进 GPU buffer；
  3.**预分配连续 GPU buffer**并减少内存碎片；
  4.**循环展开 +时序融合卷积核 +算子融合优化基于空间稀疏性），减少 HBM写回次数和全局内存请求。
- **定位补充方案**: PIP适用于非零初始视差范式；对零初始化范式如 RAFT-Stereo, PIP单独压缩效果有限,需保留少量迭代并配合 FlashGRU。

##3实验设计

###3数据集与benchmark

-**训练集 BTS**: Sceneflow, CREStereo, Tartan Air, SintelStereo, FallingThings, InStereo2K.
-**超网搜索集**: Foundation Stereo Dataset (FSD)10%图像对.
-**评估 benchmark**: SceneFlow, ETH3D, KITTI2012, KITTI2015.
-**零样本泛化**: DrivingStereo不同天气条件(Sunny/Cloudy/Rainy/Foggy), D1-all指标.

###3对比方法

-**高精度迭代方法**: RAFT-Stereo, IGEV, Selective-IGEV, DEFOM-Stereo, FoundationStereo-L, S2M2-XL, MonSter/MonSter++.
-**实时方法**: BGNet+, AANet, LightStereo(S), CoEx, FastACVNet+, HITNet(L), IINet, RT-MonSter++, RT-MonSter++.
-**消融基线**: Selective-GEV(主基线), RAFT-Stereo(零初始化范式), FoundationStereo(强基线).

###3主要实验类型

-**表1域内精度与延迟对比**: SceneFlow EPE; ETH3D Bad-/RMSE; KITTI Out/D1;延迟统一384×1344 Orin NX25W FP32.
-**表2零样本泛化对比**: DrivingStereo四种天气 D1-all及平均延迟.
-**表3集成消融**: MPT/PIP/FlashGRU逐项加入;覆盖 Selective-GEV22行变体及RAFT、Foundation部分变体.
-**表4 FlashGRU效率分析**: RTX4090上320×736、640×14722K三档分辨率的RNN延迟、峰值显存和全局内存请求.

##4资源与算力

-**训练硬件**:8张 NVIDIA RTX409024GB GPU集群.
-**边缘 profiling硬件**: NVIDIA Jetson Orin NX16GB LPDDR5;整模型效率 profiling在该平台完成.
-**软件环境**: FlashGRU用 CUDA11.4/JetPack5.;表4效率测试用 CUDA12./Nsight Compute2024..
-**训练时长/步数**(文中给出):
-Stage: supernet warm-up10K steps;BTS;supernet search10K generations on10% FSD;MPT训练200K steps,lr=25e-,weight decay=5,batch size24;
-Eth/KITTI任务微调100K steps;
-Stage:PIP仅微调 update block50K steps,lr=24,batch size64.
-**未明确说明之处**:未报告总GPU小时数、总能耗或碳排;也未给出完整端到端训练墙钟时间.

##5实验数量与充分性

-**实验规模概览**
-Tab.:约20种方法跨多个数据集比较;
-Tab.:约13种方法零样本天气泛化比较;
-Tab.:22行集成消融覆盖三个基线和多种剪枝阶段;
-Tab.:6行效率测试覆盖三档分辨率和Flash开关.

-**充分性评价**
--较充分:覆盖域内精度、跨域零样本、消融和硬件效率四类证据;既有多个公开 benchmark也有边缘平台延迟;消融控制了MPT/PIP/Flash逐项贡献.
--基本客观:Tab.:延迟统一384×1344 Orin NX25W FP32条件;Tab.:注明部分结果来自引用或不同训练数据设置(SceneFlow-only vs混合预训练).
--仍有限:详细消融主要集中在Selective-GEV架构,Raft和Foundation仅少量行;FlashGRU详细访存 profiling仅在RTX4090完成,Jetson Orin NX因统一内存限制未做详细内存访问分析;未报告多次运行方差或置信区间.

##6主要结论与发现

-PIP可将32次细化压缩到1次推理,Pip-Stereo在SceneFlow EPE0.,较第二优提升13.;ETH3D Bad-Noc降低73.,BadAll降低54.,RMSE-Noc降低34.;精度可与大型多轮迭模型相当.
-Pip-Stereo在384×1344 Orin NX25W FP32下延迟0.;摘要报告320×640在Orin NX FP16为75ms,RTRTX409019ms;相比MonSterspeedup22×DEFOM14×FoundationStereo-L41×
-MPT带来整体13.%EPE下降超网搜索额外约5%;直接单次推理EPE增加0.(+32.),经PIP微调后仅增加0.(+15.).
-FlashGRU在RTX40902K1280×2944下RNN部分加速7.,峰值显存降低76.,全局内存请求降低80.;320×736仍加速94×
-PIP对非零初始视差范式有效但对RAFT类零初始化范式单独压缩有限需保留少量迭加FlashGRU
-DrivingStezero-shot平均D-all43优于多数实时方法但雨天7仍较高说明复杂天气仍有挑战
-Iterative refinement不仅是后处理细化器也是重要归纳偏置有助于跨域泛化.

##7优点

--洞察清晰:用命中率和更新像素比例量化“空间稀疏+时间冗余”,直接支撑剪枝设计
--方法组合系统:PIP解决递归深度MPT解决先验注入FlashGRU解决访存瓶颈三者互补
--无需独立单目编码器:通过教师迁移而非推理时嵌入大模型避免额外计算负担
--硬件感知强:规则簿top-k连续buffer循环展开融合针对GPU/NPU I/O优化且给出Nsight指标
--实验较全面:域内多个benchmark+DrivingStezero-shot+集成消融+边缘平台延迟+RTRTX4090访存分析
--工程价值明确:面向自动驾驶机器人等边缘实时场景提供可落地路径并开源代码链接.

##8不足与局限

--PIP适用边界:对RAFT类零初始视差范式单独剪枝效果有限仍需保留少量迭加FlashGRU说明并非所有迭架构都能压到单次
--FlashGRU依赖重要性图top-k稀疏可能对低纹理动态物体反射区域敏感若重要区域漏选可能影响细节鲁棒性文中未充分讨论失败案例
--硬件覆盖有限:详细访存 profiling仅在RTX4090完成Orin NX因统一内存限制未做细粒度分析边缘端实际收益仍需更多平台验证
--公平性注意点:Tab.:部分结果引用自其他工作且不同方法训练数据设置不完全一致(SceneFlow-only vs混合预训练);虽然作者做了标注但跨方法比较仍需谨慎解读
--实验统计不足:未报告多次运行方差显著性检验或置信区间超网搜索遗传算法成本及搜索集过拟合风险未量化
--应用限制:摘要75ms对应320×640 FP16而Tab.:384×13440.FP32显示更高分辨率下并非所有场景都满足严格实时要求复杂天气雨天D-all71仍偏高
--资源信息不完整:未给总GPU小时能耗碳排及完整端到端部署功耗适合工程复现但不利于能效评估.

（完）
