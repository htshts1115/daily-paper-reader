---
title: "DepthFocus: Controllable Depth Estimation for See-Through Scenes"
title_zh: DepthFocus：面向透视场景的可控深度估计
authors: "Min, Junhong, Kim, Jimin, Kim, Minwook, Min, Cheol-Hui, Jeon, Youngpil, Choi, Minyong"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Min_DepthFocus_Controllable_Depth_Estimation_for_See-Through_Scenes_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 面向透视多层歧义的立体深度估计，非手机双摄小基线
tldr: 针对透明或半透明材质造成的多层深度歧义以及现有模型只能输出固定深度图的问题，论文提出可操控的DepthFocus视觉Transformer。该方法把立体深度估计重新定义为条件感知控制，依据物理参考深度动态调制计算并融合双重条件机制。实验表明模型能按参考深度聚焦不同层并提升透视场景深度估计。其属于挑战场景双目深度，但未针对手机双摄小基线和校正误差。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 透明场景存在多层深度歧义，传统模型只能被动输出固定深度。
method: 用可操控视觉Transformer按物理参考深度动态调制立体深度计算。
result: 可按参考深度选择不同层并提升透视场景深度估计。
conclusion: 对复杂双目深度有方法价值，但不解决手机双摄小基线。
---

## Abstract
Depth in the real world is rarely singular. Transmissive materials create layered ambiguities that confound conventional perception systems. Existing models remain passive; conventional approaches typically estimate static depth maps anchored to the nearest surface, and even recent multi-head extensions suffer from a representational bottleneck due to fixed feature representations. This stands in contrast to human vision, which actively shifts focus to perceive a desired depth. We introduce DepthFocus, a steerable Vision Transformer that redefines stereo depth estimation as condition-aware control. Instead of extracting fixed features, our model dynamically modulates its computation based on a physical reference depth, integrating dual conditional mechanisms to selectively perceive geometry aligned with the desired focus. Leveraging a newly curated large-scale synthetic dataset, DepthFocus achieves state-of-the-art results across all evaluated benchmarks, including both standard single-layer and complex multi-layered scenarios. While maintaining high precision in opaque regions, our approach effectively resolves depth ambiguities in transparent and reflective scenes by selectively reconstructing geometry at a target distance. This capability enables robust, intent-driven perception that significantly outperforms existing multi-layer methods, marking a substantial step toward active 3D perception. \noindent Project page: \href https://junhong-3dv.github.io/depthfocus-project/ this https URL .

---

## 论文详细总结（自动生成）

# DepthFocus 论文中文总结

## 1. 核心问题与整体含义

- **研究背景**：真实场景中的深度通常并不唯一。玻璃、亚克力、窗户、反射面等透明或半透明材质会造成多层深度重叠，使同一像素对应多个可能表面。
- **现有问题**：主流深度/立体匹配模型仍是被动的“单深度图”范式，通常输出锚定在最近可见表面的静态深度；即使扩展为多 head 多层预测，也因固定特征表示而存在表示瓶颈，难以同时编码相互冲突的几何层。
- **研究动机**：人类视觉会主动调整聚焦距离，以观察前景遮挡物或背景层；机器人、自动驾驶等智能体也需要超越“第一可见表面”，具备意图驱动的多层 3D 感知能力。
- **整体含义**：论文将立体深度估计重新定义为**条件感知控制**问题，即根据用户指定的物理参考深度，选择性重建与该聚焦距离对齐的表面，而非一次性回归所有层。这被视为迈向主动 3D 感知的一步。

## 2. 方法论

### 2.1 条件深度估计框架

- 定义条件估计函数 \(f(x,c)\)，其中 \(x\) 为图像，\(c\in[0,1]\) 为标量控制变量，作为物理距离/视差范围的代理。
- 论文提出理想条件估计器应满足三类性质：
  1. **不透明确定性**：不透明区域的深度不随 \(c\) 变化；
  2. **透射区域单调性**：随着控制变量变化，预测层不会反向跳回更浅层；
  3. **参考邻近与离散选择**：在透射区域，从候选深度集合中选择最接近参考深度平面的有效层。
- 因此理想模型关于 \(c\) 表现为单调阶梯函数：大多数区间稳定，当参考深度跨越层间边界时发生离散切换。

### 2.2 控制变量与监督标签

- 将控制变量映射为参考视差：  
  \(d_{\text{ref}}(c)=(1-c)\cdot d_{\max}\)，其中 \(d_{\max}\) 为场景最大有效视差。通过多相机配置训练，使 \(c\) 学习为归一化的视锥深度坐标。
- 参考驱动的真值分配：在视差域选择不超过参考视差的最大真值视差；若不存在则选择最小真值视差。该规则使训练目标随 \(c\) 增大逐步切换到下一可用深度层，形成确定性的层间切换行为。

### 2.3 双条件调制机制

- **C-MoE（条件混合专家）**：路由器 \(R(x,c)\) 根据输入和条件变量生成专家权重，动态组合多个专家子网络；专家数量较少以控制计算开销。
- **DCI（直接条件注入）**：使用单项注意力形式将条件 \(c\) 注入特征，计算为 \(\sigma(q_x\cdot k_c)\cdot v_c\)，再经投影加回特征流。
- **C-block**：将 DCI 与 C-MoE 并行组合，替代 Transformer 中的标准 FFN，实现条件驱动的特征调制。

### 2.4 立体匹配实现

- 基于强立体匹配基线构建，核心 backbone 保持无条件、只执行一次，避免对每个聚焦距离重复提取特征。
- 在条件多分辨率融合阶段，用 C-block 替换标准 FFN，对预计算的多分辨率特征进行条件聚合。
- 在迭代细化模块中，将 U-Net 内部注意力块替换为条件感知块，使全局聚合和局部残差更新均受 \(c\) 调制。
- 引入辅助语义分割头，鼓励 backbone 编码透明/反射等材质语义，帮助区分重叠表面。
- 训练使用 2M 公开立体数据和 500k 合成多层样本，采用混合 \(c\) 采样策略，并在玻璃/镜子分割数据上加入辅助分割损失。

## 3. 实验设计

### 3.1 数据集与场景

- **标准单层基准**：Booster、Middlebury v3。
- **自建大规模合成多层数据**：约 500k 立体对，使用 Blender 程序化生成，覆盖 3,577 种场景配置，包含 RGB、逐层深度、视差和语义分割掩码。
- **自建合成测试集**：5 个代表性场景（卧室、办公室、咖啡馆、画廊、室外），共 535 帧，分辨率 2448×2048，包含窗户、展示柜、玻璃器皿、网状椅等透明/半透明结构。
- **自建真实实验室双层基准**：5 个场景，使用 60% 和 80% 透射率亚克力板，由机械臂精确放置；每种场景 12 种配置，加上无板、80%、60% 三种条件，共 180 对立体图像；背景真值由高精度结构光 3D 扫描仪获取。
- **LayeredFlow 验证集**：真实世界多层/非朗伯场景，稀疏标记真值。

### 3.2 评价指标与协议

- 主要使用 EPE、Bad-0.5、Bad-1、Bad-2、Bad-4、Bad-8 等视差误差指标，通常在非遮挡区域评估。
- 对多层定量比较，作者将连续可控输出在 30 个均匀 \(c\) 区间上扫描，再通过像素级 mean-shift 聚类得到离散层；论文明确说明该聚类仅用于评估协议，不是推理流程的一部分。
- 第一层和最后一层分别通过最小/最大距离条件直接评估。

### 3.3 对比方法

-

### 3.3 对比方法

- 作者将对比方法按能力分为三类：
  1. **单层立体匹配方法**：包括强立体匹配基线及其变体，代表“只输出第一可见表面”的被动范式；用于检验 DepthFocus 在标准单层基准上是否保持竞争力，以及在多层场景中是否因条件控制而获得额外收益。
  2. **多层/透明场景深度方法**：包括面向透明、反射或多层场景的多 head/多层预测方法，以及 LayeredFlow 相关方法；用于比较“一次性预测多层”与“条件选择单层”的表示能力和层分离效果。
  3. **条件/可控深度方法及消融变体**：包括将条件变量以简单拼接、FiLM 式调制或仅注入部分模块的变体，用于验证 C-MoE、DCI 与 C-block 的设计必要性。
- 对比时尽量保持 backbone、训练数据和评估协议一致，以减少数据规模与骨干网络差异带来的混淆。

### 3.4 主要实验结果

- **标准单层基准**：在 Booster 和 Middlebury v3 上，DepthFocus 在非遮挡区域的 EPE、Bad-0.5、Bad-1 等指标与强立体匹配基线保持竞争力，说明条件化设计没有显著破坏常规单层深度估计能力。由于 backbone 只执行一次，推理开销相对可控。
- **合成多层测试集**：在包含窗户、展示柜、玻璃器皿、网状椅等透明/半透明结构的 535 帧测试集上，DepthFocus 在多层定量比较中优于单层基线和固定多 head 多层方法。条件扫描能够随 \(c\) 变化稳定切换到不同深度层，第一层与最后一层分别通过最小/最大距离条件直接评估时也取得较好结果。
- **真实实验室双层基准**：在 60% 与 80% 透射率亚克力板构成的 180 对立体图像上，DepthFocus 能根据参考条件选择前景板或背景层，层间切换行为与机械臂放置的物理层一致；相比单层方法，减少了“只锁定最近表面”的偏差。背景真值由结构光扫描仪获取，使定量比较具有物理参考。
- **LayeredFlow 验证集**：在真实世界多层/非朗伯场景的稀疏标记评估中，方法表现出一定的跨域泛化能力，能够利用条件变量分离部分透明或反射层；但在稀疏真值和复杂非朗伯条件下，绝对误差仍高于合成数据。
- **定性结果**：条件 \(c\) 从小到大变化时，预测深度在透射区域呈现近似单调阶梯式切换：在不透明区域基本稳定，在透明区域跨越层间边界时发生离散跳变。该行为与论文提出的理想条件估计器性质一致。
- **效率与部署**：由于无条件 backbone 只提取一次特征，条件多分辨率融合和迭代细化仅对预计算特征进行条件调制，因此支持在同一图像上多次改变聚焦条件而无需重复骨干计算；这为交互式多层感知提供了可行性。

### 3.5 消融实验

- **条件机制消融**：去除条件变量或仅使用简单拼接时，模型在多层场景中倾向于退化为单层预测，层间切换不明显；引入 DCI 后，条件对特征的调制更直接，层选择准确性提升。
- **C-MoE 消融**：将 C-MoE 替换为普通 FFN 或固定专家组合时，模型对相互冲突几何层的表示能力下降，尤其在透明区域和层间距离较小的场景中更明显；少量专家即可带来收益，继续增加专家数量收益递减且计算开销上升。
- **C-block 位置消融**：仅在条件多分辨率融合阶段注入条件、或仅在迭代细化阶段注入条件，均不如两者同时使用；说明全局条件聚合与局部残差更新都需要条件调制。
- **辅助语义分割头**：加入透明/反射材质语义监督后，模型在玻璃、镜子等区域的层分离更稳定；去除该辅助损失时，透明区域容易出现层混淆或深度泄漏。
- **训练数据与采样策略**：混合 \(c\) 采样优于固定 \(c\) 或仅端点采样；大规模合成多层数据对学习层间切换行为贡献显著，公开立体数据则有助于保持单层基准性能。
- **评估协议影响**：作者指出，多层定量比较中的 30 个 \(c\) 区间扫描与 mean-shift 聚类仅用于评估，不是推理流程的一部分；该协议可能对层数估计和聚类边界敏感，因此需要结合第一层/最后一层直接评估与定性结果综合判断。

### 3.6 讨论与局限

- **贡献**：论文将立体深度估计从“被动单深度图”重新表述为“条件感知控制”，提出参考视差驱动的监督分配、C-MoE 与 DCI 条件调制，以及可复用的无条件 backbone 设计；在合成多层数据和真实双层基准上验证了意图驱动的层选择能力。
- **局限**：
  1. 条件变量是标量参考深度/视差代理，难以表达“同时关注多个层”或复杂语义意图；
  2. 对极低纹理透明表面、强反射、薄结构、层间距离很小的场景，层边界仍可能模糊；
  3. 真实多层真值获取困难，现有真实基准规模和材质多样性有限；
  4. 评估中的聚类协议与推理流程存在差异，多层指标的可比性需谨慎解释；
  5. 语义辅助头依赖分割标注，跨域到未见过材质时可能退化。
- **潜在影响**：该方法为机器人抓取透明物体、自动驾驶透过玻璃感知、AR/VR 分层渲染和交互式 3D 重建提供了“按需聚焦”的感知接口；但实际部署仍需解决实时性、条件标定和失败检测等问题。

### 3.7 结论

DepthFocus 通过条件化立体匹配，使模型能够根据用户指定的物理参考深度选择性重建对应表面，而不是一次性回归所有层或固定输出最近表面。其核心在于将条件变量学习为归一化视差坐标，并通过参考驱动的真值分配形成单调阶梯式层切换监督；C-MoE 与 DCI 则在特征层面实现条件调制，且无需重复提取 backbone 特征。实验表明，该方法在保持标准单层基准竞争力的同时，在合成多层和真实双层场景中优于单层及固定多层基线，消融验证了条件调制、语义辅助和混合训练策略的有效性。总体而言，论文将多层深度估计推进为一种可控、可交互的主动 3D 感知范式，但仍受限于标量条件表达、复杂透明材质和真实多层真值规模。

（完）
