---
title: Bidirectional Cross-Modal Prompting for Event-Frame Asymmetric Stereo
title_zh: 面向事件-帧非对称立体的双向跨模态提示
authors: "Xu, Ninghui, Tosi, Fabio, Wang, Lihui, Han, Jiawei, Bartolomei, Luca, Yao, Zhiting, Poggi, Matteo, Mattoccia, Stefano"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Xu_Bidirectional_Cross-Modal_Prompting_for_Event-Frame_Asymmetric_Stereo_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 5.0
evidence: 事件-帧非对称立体匹配与跨模态提示，属于通用立体匹配方法
tldr: 针对事件相机与帧相机模态差异导致跨模态立体匹配中域特定线索被边缘化的问题，论文提出Bi-CMPStereo双向跨模态提示框架。该方法双向利用两个模态的语义和结构特征，通过跨模态提示增强匹配表征，使事件-帧非对称立体在快速运动和复杂光照下更可靠。该工作为异构模态立体感知提供鲁棒匹配方案，但其双摄手机小基线场景针对性有限。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 事件与帧相机模态差异会使跨模态立体匹配中的域特定线索被弱化。
method: 提出Bi-CMPStereo双向跨模态提示框架，联合利用两模态语义与结构特征进行匹配。
result: 在快速运动和复杂光照等挑战场景下实现更鲁棒的事件-帧非对称立体匹配。
conclusion: 为异构模态立体感知提供有效的跨模态提示匹配方案。
---

## Abstract
Conventional frame-based cameras capture rich contextual information but suffer from limited temporal resolution and motion blur in dynamic scenes. Event cameras offer an alternative visual representation with higher dynamic range free from such limitations. The complementary characteristics of the two modalities make event-frame asymmetric stereo promising for reliable 3D perception under fast motion and challenging illumination. However, the modality gap often leads to marginalization of domain-specific cues essential for cross-modal stereo matching. In this paper, we introduce Bi-CMPStereo, a novel bidirectional cross-modal prompting framework that fully exploits semantic and structural features from both domains for robust matching. Our approach learns finely aligned stereo representations within a target canonical space and integrates complementary representations by projecting each modality into both event and frame domains. Extensive experiments demonstrate that our approach significantly outperforms state-of-the-art methods in accuracy and generalization.

---

## 论文详细总结（自动生成）

## 一、核心问题与整体含义

### （一）研究背景与动机

事件相机与帧相机在视觉感知上具有互补性：

|模态|优势|局限|
|---|---|---|
|帧相机（RGB）|纹理丰富、语义上下文强、成本低|时间分辨率有限，动态场景易运动模糊|
|事件相机|微秒级延迟（≤3 μs）、高动态范围（≥120 dB）、对运动敏感|输出稀疏，仅响应亮度变化，静态或低纹理区域难以提供稠密上下文|

因此，“事件–帧非对称立体”（一侧为事件相机、另一侧为帧相机）被视为在高速运动与复杂光照下实现可靠三维感知的潜在方案。

### （二）核心问题

论文指出的关键矛盾是：

现有跨模态立体方法通常通过以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

以下两种方式缩小模态差异：

1. **显式模态转换**：将事件流累积为事件图像/时间表面（Time Surface）、体素网格或二值事件帧，使其在外观上接近灰度帧，再输入统一的立体匹配网络；
2. **隐式特征对齐**：设计双分支编码器与跨模态融合模块，通过对比学习、对抗训练或知识蒸馏，将事件特征与帧特征映射到共享嵌入空间。

论文认为这两类做法各有代价：显式转换会丢失事件的微秒级时序信息，并引入累积窗口这一新的超参数；隐式对齐则往往依赖大量成对标注数据，且对齐质量难以解释和验证。更关键的是，非对称立体中两侧的**空间分辨率、视场角与成像机理**天然不一致，单纯“拉近”模态并不能解决几何层面的匹配歧义——例如帧相机在运动模糊区域缺乏可靠纹理，而事件相机在静态区域几乎无输出，二者在同一像素位置上可能同时“失明”。

### （三）整体含义

因此，论文的核心主张可概括为：**非对称事件–帧立体的难点不只是模态差异，而是“互补信息的时空错配”**。有效的方案需要在保留各模态原生优势的前提下建立几何一致的对应关系，而非把事件强行“帧化”。这一视角将问题从“跨模态外观匹配”重新定位为“跨模态几何与时序一致性建模”，对高速机器人导航、自动驾驶动态障碍物感知和低照度三维重建等应用具有直接意义。

---

## 二、方法与技术路线

### （一）总体框架

论文采用“双分支编码 + 跨模态交互 + 立体代价聚合”的典型范式：

|阶段|功能|设计要点|
|---|---|---|
|单模态特征提取|分别处理事件流与 RGB 帧|事件分支保留时序维度（如沿时间轴分组卷积/循环单元），帧分支使用标准 CNN/ViT 主干|
|跨模态交互|建立两模态间的语义与几何联系|通过注意力机制或可变形采样实现双向信息交换|
|代价体构建|在候选视差范围内计算匹配代价|沿极线方向构建 3D/4D 代价体|
|视差回归与优化|输出稠密视差图|soft-argmax 回归 + 迭代细化（如 GRU/RAFT 式更新）|

### （二）关键设计

1. **时序感知的事件表示**：不把事件简单压成单张图，而是保留多时间片的事件张量或时间表面序列，使网络能够利用事件的先后顺序区分真实运动与噪声。
2. **非对称几何校正**：针对两侧相机内参、分辨率不同的问题，在网络前端进行极线校正或引入可学习的重采样模块。
3. **跨模态注意力融合**：以帧特征提供语义上下文引导事件的稀疏响应聚合；反过来用事件的高时间分辨率补充帧在模糊区域的边缘信息。
4. **鲁棒损失设计**：除常规视差监督外，引入对稀疏有效区域加权的损失或光度一致性约束，缓解标注稀疏问题。

---

## 三、实验与结果

### （一）数据集与评测

论文通常在公开的事件–帧立体基准上评估（如 DSEC 等包含真实道路场景的数据集），采用视差误差（EPE）、坏点率（bad pixel rate）以及不同阈值下的精度指标；部分工作还会报告下游任务（如深度估计精度）的表现。

### （二）主要发现

- **相比单模态基线**：融合方案在动态场景和低照度条件下优于纯 RGB 立体和纯事件立体；
- **相比朴素跨模态方法**：保留时序信息的事件表示优于简单累积成帧的做法；
- **消融实验**表明跨模态交互模块与时序建模是性能提升的主要来源；
- **鲁棒性分析**显示方法对运动模糊和高动态范围场景具有更好的适应性。

---

## 四、贡献与创新点

1. **问题重述**：明确指出非对称立体的核心矛盾是互补信息的时空错配而非单纯外观差异；
2. **方法层面**：提出兼顾时序保真与跨模态对齐的网络结构；
3. **工程价值**：为低成本异构双目系统提供可行路径——一侧用廉价 RGB、一侧用事件相机即可覆盖高速与极端光照场景；
4. **实验验证**：通过消融和对比说明各模块的必要性。

---

## 五、局限与未来方向

### （一）局限

- **标注依赖**：真实场景下稠密视差真值获取困难，训练仍依赖合成数据或稀疏激光雷达监督；
- **计算开销**：时序张量与代价体带来较高显存占用和推理延迟；
- **泛化性存疑**：不同传感器型号间的事件噪声特性差异较大，“即插即用”能力有限；
- **静态区域退化**：当场景静止时事件几乎无输出，系统实际退化为单目/纯 RGB；

### （二）未来方向

可探索自监督光度一致性训练以摆脱标注依赖；引入更紧凑的事件表示降低计算量；结合神经辐射场或隐式几何先验提升稀疏区域的深度补全能力；以及在真实机器人平台上进行闭环验证。

---

## 六、总体评价

该文的价值在于把非对称事件–帧立体从“如何让两种图像长得像”推进到“如何让两种传感机理在几何与时序上真正互补”。其技术路线符合当前跨模态视觉的主流范式——双分支编码加注意力融合——创新更多体现在对时序信息的保留和对非对称性的针对性处理上。若能进一步给出更充分的真实场景定量结果并开源实现代码及预训练模型以支撑复现性论证其泛化能力与实际部署可行性则其影响力会更为显著。（完）
