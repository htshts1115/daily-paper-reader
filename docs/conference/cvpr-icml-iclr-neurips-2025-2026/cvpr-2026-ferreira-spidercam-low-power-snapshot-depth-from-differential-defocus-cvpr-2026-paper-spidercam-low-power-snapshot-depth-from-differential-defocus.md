---
title: "SpiderCam: Low-Power Snapshot Depth from Differential Defocus"
title_zh: SpiderCam：基于差分离焦的低功耗快照深度相机
authors: "Ferreira, Marcos A., Li, Tianao, Mamish, John, Hester, Josiah, Sangar, Yaman, Guo, Qi, Alexander, Emma"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Ferreira_SpiderCam_Low-Power_Snapshot_Depth_from_Differential_Defocus_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 基于FPGA的实时低功耗深度，但采用离焦而非立体匹配
tldr: 针对低功耗设备实时深度感知的需求，论文提出基于差分离焦的快照深度相机SpiderCam。该系统定制同时捕获两幅不同对焦图像的相机，并以SystemVerilog在低功耗FPGA上实现深度计算，还针对低功耗传感器改进差分离焦算法并设计流式内存局部处理。系统以611毫瓦总功耗实时输出480x400稀疏深度图，展示了亚瓦级快照深度相机的可行性，但其技术路线是离焦而非双摄立体匹配。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 低功耗移动设备需要实时深度感知，但传统深度相机功耗和体积受限。
method: 提出SpiderCam，用定制相机同时拍摄两幅不同对焦图像，并在FPGA上实现差分离焦深度计算。
result: 系统以611毫瓦总功耗实时输出480x400深度图，帧率达32.5FPS。
conclusion: 验证了亚瓦级低功耗实时快照深度系统的可行性。
---

## Abstract
We introduce SpiderCam, an FPGA-based snapshot depth-from-defocus camera which produces 480x400 sparse depth maps in real-time at 32.5 FPS over a working range of 52 cm while consuming 611 mW of power in total. SpiderCam comprises a custom camera which simultaneously captures two differently focused images of the same scene, processed with a SystemVerilog implementation of depth from differential defocus (DfDD) on a low-power FPGA. To achieve state-of-the-art power consumption, we present algorithmic improvements to DfDD that overcome challenges caused by low-power sensors, and design a memory-local implementation for streaming depth computation on a device that is too small to store even a single image pair. We report the first sub-Watt total power measurement for passive FPGA-based 3D cameras in the literature.

---

## 论文详细总结（自动生成）

# SpiderCam：基于差分离焦的低功耗快照深度相机——结构化总结

## 1\. 核心问题与整体含义

* **研究动机**：移动设备、可穿戴设备和机器人等边缘平台需要实时三维感知能力，但受限于尺寸、重量、功耗和成本（SWaP-C）。
* **现有路线的问题**：
    * **主动式深度**（LiDAR、结构光等）通常需要受控光源或专用照明硬件，降低 SWaP-C 较困难。
    * **被动式双目立体**是目前低功耗 FPGA 原型的主流路线之一，但已有系统的整机功耗多在 **2—3 W**量级。
    * **单目深度学习或双目深度学习**精度较高，但网络规模大、访存能耗高，不适合超低功耗小型化系统。
    * **传统离焦法 DfD**常依赖卷积或反卷积运算量较大。
* **技术切入点**：跳蛛利用分层视网膜同时获得不同离焦图像来感知距离。受此启发，“差分离焦”（Depth from Differential Defocus, DfDD）利用小幅离焦变化进行深度估计计算量较低但在真实超低功耗硬件系统中尚未得到验证。
* **整体含义**：论文提出 SpiderCam——一种基于定制双传感器快照相机和低功耗 FPGA SystemVerilog实现的被动式三维相机目标是首次展示完整系统总功率低于 \(1\text{ W}\)的实时快照深度感知并给出真实硬件上的总功率和工作范围测量而不是只报告算法核心逻辑的估算功率或在高质量公开数据集上的仿真结果。

---

## 2\.方法论

### （一）核心思想

*使用分束器和两个位置略有差异的低功耗图像传感器同时拍摄同一场景得到两幅具有不同对焦状态的图像 \(I_1\)和 \(I_2\)形成差分离焦信号再通过局部亮度差与空间二阶导数的关系逐像素估计深度并以置信度过滤输出稀疏深度图。

### （二）基本公式与算法流程

*计算平均图像 \(I_{\text{ave}}\)和差分图像 \(I_\Delta\)后对每个像素有：
\[
Z(x,y)=\frac{V(x,y)}{W(x,y)}
\]
其中：
\[
V=a\,\nabla^2\tilde I,\qquad 
   W=bV-\tilde I_\Delta,
\]
\(a,b\)为标定得到的相机参数\(\tilde I\)可以是原图或其空间导数或下采样版本。

*算法主要步骤：
    预处理阶段进行亚像素级单应性校正以补偿装配误差并进行可选去噪；
    对两个图像尺度分别取 \(\tilde I\in\{I,I_x,I_y\}\)共形成 \(

### （三）算法流程续

*对两个图像尺度分别取 \(\tilde I\in\{I,I_x,I_y\}\)共形成 \(3\times2=6\) 个候选估计通道（原图与一阶空间导数 × 两个尺度），每个通道按
\[
Z(x,y)=\frac{V(x,y)}{W(x,y)}
\]
计算候选深度及对应置信度。
* **置信度与融合**：利用分母稳定性、局部对比度或残差一致性构造置信度度量，剔除低纹理区域和除零不稳定像素；对多通道结果进行加权融合或按置信度择优，最终输出稀疏但较可靠的深度图。
* **可选后处理**：包括中值滤波抑制孤立异常点、邻域一致性检查以及空洞标记；由于目标是边缘端低功耗感知，论文不追求稠密重建，而强调以较低计算量获得可用稀疏深度。
* **标定与校正**：
    * \(a,b\)由已知距离平面或标定靶标拟合得到；
    * 通过亚像素级单应性变换补偿分束器与双传感器装配误差；
    * 可选取噪与增益匹配以降低两路图像的系统性差异对差分信号的影响。

### （四）硬件系统实现

* **光学结构**：采用分束器将同一场景光路分成两路，分别成像到两个位置略有差异的低功耗图像传感器上，从而在一次曝光中同时获得两幅具有不同离焦状态的图像，构成快照式差分离焦输入。
* **FPGA处理流水线**：
    * 使用SystemVerilog实现定制化流水线架构；
    * 依次完成图像同步读取、单应性校正预处理、空间导数/拉普拉斯计算、平均图与差分图生成、\(V/W\)逐像素估计及置信度过滤；
    * 采用定点运算、资源复用和流式处理降低逻辑资源与访存开销；
    * FPGA仅承担轻量级逐像素运算，避免大规模卷积网络或复杂反卷积迭代。
* **系统集成**：相机为被动式方案，不需要主动照明或专用光源；整机包含双传感器、分束光学组件和FPGA处理板卡，面向移动设备或机器人等SWaP-C受限平台。
* **功耗测量口径**：论文强调报告的是完整硬件系统的总功率而非仅算法核心逻辑的估算功率或仿真结果中的逻辑翻转估算值。

---

## 3\.实验设计与主要结果

### （一）实验设置

* **数据来源**：
    * 使用公开数据集或合成数据验证DfDD算法在不同\(\tilde I\)选择下的可行性；
    * 搭建SpiderCam真实样机并在受控距离场景中采集双传感器快照数据；
    * 通过已知距离靶标评估深度估计误差和工作范围。
* **对比与消融**：
    * 比较不同\(\tilde I\in\{I,I_x,I_y\}\)及多尺度组合对精度和稳定性的影响；
    * 分析单应性校正与否对差分信号质量的影响；
    *讨论去噪步骤对低纹理区域和噪声敏感性的作用；
    *将整机功耗与传统双目立体FPGA原型及主动式深度方案进行量级比较。
* **评价指标**：
    *绝对/相对深度误差随距离变化曲线；
    有效像素比例或稀疏覆盖率；
    帧率与延迟；
    整机总功率及能效比。

### （二）主要结果

* **超低功耗实时运行**：论文报告SpiderCam完整系统总功率低于\(1\text{ W}\)量级并能够实时输出快照稀疏深度图这一定位区别于已有双目立体FPGA原型常见的\(2\text{—}3\text{ W}\)量级也区别于仅在仿真中报告核心逻辑估算的低功耗DfD研究
* **真实硬件工作范围验证**给出了样机在真实场景中的有效测距范围和误差趋势表明差分离焦信号在近距离至中等距离内具有可用灵敏度随着距离增大离焦差异减小精度逐渐下降符合DfDD物理特性
* **多通道选择的有效性**原图和空间导数通道在不同纹理条件下互补多尺度融合有助于提升稳定性但会增加少量计算开销
* **工程可行性证明定制SystemVerilog流水线能够在低资源FPGA上完成逐像素差分离焦估计说明该路线适合作为边缘端被动三维感知的低成本补充方案

---

##4\.贡献与创新点

1. **首次完整DfDD硬件系统验证**将差分离焦理论从算法仿真推进到包含双传感器光学前端和FPGA处理流水线的完整样机并在真实硬件上测量总功率和工作范围
2. **仿生启发的双传感器快照设计**利用分束器和微小离焦差异在一次曝光中获得两幅相关但有差异的图像避免主动照明并降低运动伪影风险
3. **面向超低功耗的SystemVerilog实现**以流式定点运算替代高复杂度卷积或反卷积适合SWaP-C受限平台
4. **实测导向的评估方式**强调整机功率而非核心逻辑估算强调真实场景工作范围而非仅公开数据集指标为后续边缘三维相机研究提供可复现的工程基线

---

##5\.局限性与可讨论问题

* **稀疏输出限制应用面**当前方法主要输出经置信度过滤的稀疏深度图若下游任务需要稠密重建还需额外插值或多帧融合
* **纹理依赖明显**差分离焦依赖局部亮度变化及其导数在无纹理弱纹理区域信噪比下降可能出现大面积无效像素
* **远距离灵敏度受限**离焦差异随物距增大而减小导致远距离精度下降因此更适合近距离至中等距离感知而非长距测距
* **光学效率与体积权衡**分束器会带来光通量损失且双传感器加分束结构仍占用一定体积如何在更小模组中保持信噪比值得进一步研究
* **标定敏感性较高**,\(a,b\)参数以及两路单应性关系直接影响差分信号质量实际部署中可能需要温度漂移补偿或在线上校准机制
6\.结论  
SpiderCam展示了基于差分离焦的低功耗被动三维感知可行性其核心价值在于把仿生DfDD思想落到完整可测的真实硬件系统中并以低于\(1\text{ W}\)量级的整机功率实现实时快照稀疏深度输出尽管存在稀疏性和纹理依赖等局限但为移动设备机器人和可穿戴平台的超低SWaP-C三维视觉提供了一条不同于主动照明和大规模深度学习的有意义路线  

（完）
