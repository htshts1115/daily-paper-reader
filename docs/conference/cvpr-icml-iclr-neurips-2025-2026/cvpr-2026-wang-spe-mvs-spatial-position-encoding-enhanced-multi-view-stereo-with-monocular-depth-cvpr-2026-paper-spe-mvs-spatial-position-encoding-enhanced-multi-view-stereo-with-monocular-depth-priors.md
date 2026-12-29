---
title: "SPE-MVS: Spatial Position Encoding Enhanced Multi-View Stereo with Monocular Depth Priors"
title_zh: SPE-MVS：融合单目深度先验的空间位置编码增强多视图立体
authors: "Wang, Shaoqian, Sun, Jiadai, Hou, Bosen, Wang, Qiang, Fan, Bin, Li, Bo, Lu, Bin, Dai, Yuchao"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_SPE-MVS_Spatial_Position_Encoding_Enhanced_Multi-View_Stereo_with_Monocular_Depth_CVPR_2026_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 单目深度先验增强多视图立体处理挑战区域，非手机双摄立体
tldr: 针对学习式多视图立体过度依赖跨视角光度一致性、在挑战区域性能下降的问题，论文提出SPE-MVS框架。方法利用单目深度先验构建统一度量空间中的空间位置编码，并与图像特征共同用于代价体构建。该设计可缓解弱纹理或光度不一致区域的匹配歧义。其属于多视图立体深度增强，但未面向手机双摄小基线和校正误差。
source: CVPR-2026-Accepted
selection_source: conference_retrieval
motivation: 多视图立体在弱纹理等低光度一致性区域容易匹配失败。
method: 用单目深度先验构建空间位置编码并增强多视图代价体。
result: 改善挑战区域的多视图立体深度估计与匹配鲁棒性。
conclusion: 对弱纹理双目深度有借鉴，但非双摄小基线方案。
---

## Abstract
Learning-based Multi-View Stereo (MVS) methods have become the mainstream in the field, relying on the construction of cost Learning-based Multi-View Stereo (MVS) methods have become the mainstream in the field, relying on the construction of cost volumes through multi-view feature similarity computation. However, existing methods depend heavily on photometric consistency across views, leading to poor performance in challenging regions. To overcome this limitation, we propose SPE-MVS, a novel MVS framework enhanced with Spatial Position Encoding (SPE). The SPE represents the 3D positional information of pixels in each image within a unified metric space, constructed using monocular depth priors. We integrate the SPE alongside image data as input and introduce a Photometric-Spatial Hybrid Feature Extractor, along with an SPE-enhanced cost volume construction module. These components incorporate spatial position-based similarity computation, substantially improving robustness in challenging areas. Furthermore, we propose a Monocular Depth-guided Enhancement (MDGE) module that enhances depth probability map using monocular depth priors, thereby further boosting the depth estimation performance. Extensive experiments demonstrate that our method significantly improves reconstruction quality in difficult regions and achieves state-of-the-art (SOTA) performance on multiple benchmarks. The code will be released at https://github.com/bdwsq1996/SPE-MVS.

---

## 论文详细总结（自动生成）

## SPE‑MVS：融合单目深度先验的空间位置编码增强多视图立体 ——论文总结

### 一、核心问题与研究动机

* **背景**：学习式多视图立体方法已成为主流范式。这类方法通常遵循“特征提取 →代价体构建 →正则化 →深度回归”的四阶段流程；其本质是通过计算跨视角的光度相似性来度量匹配程度。
* **核心痛点**：现有方法过度依赖跨视角光度一致性假设。在**弱纹理区域**和**非朗伯表面**等挑战场景中，光度差异不明显甚至失效，导致匹配歧义大、重建鲁棒性差。
* **解决思路**：引入额外的几何先验。近期度量级单目深度估计模型能够从单张图像加稀疏深度生成尺度一致的稠密深度图；虽然其绝对精度不及 MVS，但在弱纹理和非朗伯区域具有优异的表面连续性与鲁棒性。因此作者提出利用单目深度先验构造跨视角统一的**空间位置编码 SPE**作为补充输入。
* **整体含义**：将“光度匹配”扩展为“光度+空间位置”混合匹配范式；同时通过 MDGE模块进一步利用单目先验优化深度概率图；最终提升复杂真实场景下的重建质量与完整性。

###二、方法论

####核心思想
利用每个视角的单目度量深度先验计算像素在参考视图坐标系下的归一化三维坐标即 SPE；将 SPE与原图像并列作为网络输入共同参与特征提取与代价体构建从而缓解对纯光度匹配的依赖并辅以 MDGE模块渐进式增强深度概率图。

####关键技术细节与流程

* **度量单目深度的获取**
 *先用 COLMAP对场景全部图像做稀疏重建得到各视角稀疏深度图；
 *再将每张图像及其稀疏深度输入 Prior Depth Anything PDA模型得到尺度一致的稠密度量级单目深度预测 {Dᵢᵐ}ᵢ₌₀ᴺ⁻¹ 。

* **空间位置计算**
 *对参考视图像素 p=[u₀,v₀]，其三维坐标 P₀=D₀ᵐ(p)·K₀⁻¹·[u₀,v₀ ,1]ᵀ；
 *对源视图 i>0像素 p=[uᵢ,vᵢ]，经旋转平移变换到参考坐标系 Pi=Dᵢᵐ(p)·Ri·(Ki⁻¹·[uᵢ,vᵢ ,1]ᵀ)+ti；
 *其中 K为内参矩阵 Ri ti为相对位姿参数 。

* **归一化**
 *以参考视图中高 H宽 W最大深度 dmax确定三轴最大值 [ Xmax,Ymax,dmax ] ᵀ=dmax·K₀⁻¹·[W,H ,1 ] ᵀ；
 *逐像素归一化得到 Si∈ℝ³ˣᴴˣᵂ即 SPE表示统一度量空间中的归一化三维位置 。

* **Photometric‑Spatial Hybrid Feature Extractor PSHF**
 *采用双分支融合 FPN结构分别对原图像 {Ii}和对应 SPE {Si}做多尺度编码并在解码端聚合；
 *输出四个尺度 k∈{0123}的混合特征 Fkⁱ分辨率分别为 H/2³⁻ᵏ × W/2³⁻ᵏ通道数依次64 /32 /16 /8 。

* **SPE‑Enhanced Cost Volume Construction SPEC**
 *在各尺度 k上同时构建两类相关量：
 –基于混合特征的 group‑wise相关 ci,k_F(p,dⱼ)=⟨Fk₀(p), Fk_i(pi,j)⟩g；
 –基于 SPE的直接平方差 ci,k_S(p,dⱼ)=(Sk₀(p)−Sk_i(pi,j))²；
 *分别加权聚合得到 Ck_F与 Ck_S后经三维卷积融合 Ck=f3d([f3d(Ck_S),Ck_F])再正则化输出初始概率体 Pinit^k 。
 *其中源视图投影 pi,j由平面扫描假设 dⱼ经 Ki(Ri(K₀⁻¹p dⱼ)+ti)计算得到 。

* **Monocular Depth‑guided Enhancement MDGE**
分两阶段渐进增强概率体：
 –第一阶段 MFE Monocular Feature‑based Enhancement ：结合参考图像特征 Fk₀ 、冻结预训练单目模型提取的多尺度单目特征 Fkm以及初始概率体 Pinit^k ，通过二维卷积分支与三维卷积分支并行处理后相加更新 Pf^k=f3d(f3d(Pinit^k)+f2d([Fk₀,Fkm,Pinit^k]))；
 –第二阶段 MDE Monocular Depth‑based Enhancement ：将上述输入替换为几何导向的软 argmax得到的当前估计 Df^k以及缩放后的参考视图单目度量深 Dm^{0,k} ，更新 Pd^k=f3d(f3d(Pf^k)+f2d([Df^k,Dm^{0,k},Pf^k]))最终软 argmax回归精细深 D e ^ k 。

* **损失函数**
对所有尺度的三个概率体均施加交叉熵监督 L=∑_{k=03}−Pgt^k(log(Pinit^k)+log(Pf^k)+log(Pd^k)) 。

###三、实验设计

####数据集与基准测试 benchmark 
*DTU数据集用于定量评测整体质量指标包括总体误差 Accuracy Completeness单位 mm越低越好 。
*Tanks & Temples数据集用于评测泛化能力报告中间集 Intermediate和高级集 Advanced各场景及平均 F₁分数越高越好 。
另外训练阶段还使用了 Blended M VS进行微调以提升泛化能力 。

####对比方法与设置 
对比了十余种代表性学习式 M VS方法包括 Vis‑MV SN et PV SN et Effi ‑ MV S EP Net RA ‑ MV SN et ET ‑ MV SN et Geo MV SN et DS ‑ PM Net MV SF ormer Go MV S RRT ‑ MV S ETV ‑ MV SN et MV SF ormer ++以及同样使用单目先验的 Mono MV SN et等 。评估时采用动态几何一致性重投影后处理并融合成稠密点云 。DT U评估使用 N＝5张输入分辨率1152×16001600 ；T&T使用 N＝21张分辨率1056×19201920 。训练分两阶段先在 DT U上15轮再在 Blend ed M VS上10轮微调 N＝7分辨率576×768 ；优化器 Adam初始学习率00001配合 One Cycle LR调度 ；各尺度假设数 Z_k依次321684且采样间隔递减 。

###四资源与算力情况 
文中仅提及训练 /评估所用硬件平台为一款英伟达特斯拉系列显卡具体表述受文本抽取影响略有截断且**并未给出显卡具体数量及总训练时长等详细算力统计信息** 。可确认的训练配置包括两阶段共25轮迭代 Adam优化器 One Cycle LR策略以及上述批大小 /分辨率设置 。此外效率分析部分给出了推理阶段的耗时与显存占用数据例如基线耗时027秒显存42GB加入全部模块后增至058秒显存59GB其中预训练单目模型推理占005秒这属于推理开销而非训练算力统计 。总体而言论文对算力资源的披露不够充分读者难以据此精确复现硬件成本估算需注意这一局限 。

###五实验数量充分性与公平性评价 
####实验规模概览约六组主要定量实验加可视化定性比较 
①DT U上与十余种方法的定量对比表一含总体精度完整度三项指标 ；②T&T中间集高级集共十六个场景子集的 F₁分数对比表二 ；③三个提出模块 PS HF SPEC MD GE的增量消融表三共七行配置 ；④ PS HF三种结构变体的结构消融表四含拼接双编码器双分支融合三种方案 ；⑤ MD GE内部组件 MF/MD及 MF E/M DE分步消融表五共六行配置 ；⑥效率分析时间显存消耗随模块累加的表六共五行配置 。此外还有 DT U两个扫描场景的点云可视化对比图六以及与 Mono MV SN et在 T&T上的精度召回误差热力图对比图七 。

####充分性与客观性评价 
优点方面覆盖了两个主流基准测试包含强基线尤其是同属“引入单目先验”路线的 Mono MV SN et直接对照使增益归因较清晰消融设计呈增量递进逻辑较完整且专门做了结构变体对照验证了双分支设计的必要性还补充了效率权衡分析体现工程意识 。
不足之处在于所有结果均为单一随机种子下的报告未见多次运行均值方差统计显著性检验缺失存在偶然波动风险 ；消融基线选择的是移除贡献模块后的 ET ‑ MV SN et骨架并叠加了来自其他工作的数据增强策略这种组合基线的公平性虽可理解但与原始已发表数值的直接可比性略受影响需谨慎解读绝对增益幅度 ；此外仅在两个静态物体中心型基准上评测缺少跨域泛化测试如户外大场景动态物体低重叠视角等尽管引言强调自动驾驶 VR AR应用动机却无相应场景验证存在动机与应用验证之间的落差风险另外也未与传统非学习方法做直接数值对照仅停留在相关工作叙述层面因此“超越传统方法”的主张缺乏本文内实证支撑需依赖外部文献间接推断客观性有限需读者留意这些边界条件的影响程度不可忽视但也应看到该领域普遍存在类似报告惯例故不宜过度苛责而应视为改进方向提示而非致命缺陷判断依据应结合领域常规标准综合权衡避免以偏概全否定其贡献价值所在即针对挑战区域的针对性改进思路本身具有合理性和启发性值得肯定但同时保持审慎态度看待其普适性与稳健性的证据强度尚待更多独立复现验证

（承接上文）

### 六、主要贡献与创新点

1. **将单目度量深度先验转化为跨视角统一的空间位置编码（SPE）**：不是把单目深度仅当作监督信号或后处理约束，而是将其显式编码为参考视图坐标系下的归一化三维位置，并与原图像并列输入网络，使匹配依据从“纯光度相似”扩展为“光度+空间位置”的混合范式。
2. **提出 PSHF 双分支融合特征提取器**：分别对图像与 SPE 做多尺度编码并在解码端聚合，使网络在特征层面同时保留纹理信息与几何位置信息，为后续代价体构建提供更丰富的匹配描述。
3. **提出 SPEC 增强代价体构建**：在同一尺度上并行构建基于混合特征的 group-wise 相关代价与基于 SPE 的平方差代价，再经三维卷积融合与正则化，显式引入空间位置一致性约束，缓解弱纹理和非朗伯区域的光度歧义。
4. **提出 MDGE 两阶段渐进增强模块**：先利用冻结单目模型的多尺度特征增强概率体，再利用当前深度估计与参考视图单目度量深度进行几何导向的二次增强，形成“特征引导—深度引导”的渐进式概率体优化路径。
5. **实验上形成较完整的模块化验证链条**：在 DTU 与 Tanks & Temples 两个主流基准上，与多种学习式 MVS 方法及同样引入单目先验的 MonoMVSNet 对照，并通过结构消融、组件消融和效率分析说明各模块的边际贡献与开销权衡。

### 七、局限与风险提示

* **先验依赖风险**：SPE 依赖 COLMAP 稀疏重建与单目度量深度模型。若稀疏重建失败、尺度漂移或单目先验在遮挡、反光、透明区域产生系统性偏差，错误几何信息可能通过 SPE 与 MDGE 传播，反而干扰匹配。
* **场景覆盖有限**：实验集中于静态、物体中心型基准，尚未验证户外大场景、动态物体、低重叠视角、大视角变化和极端光照等情形；引言中的应用动机与实验验证之间存在一定落差。
* **训练与监督约束**：概率体交叉熵监督需要真值深度，真实场景无 GT 条件下训练受限；多视图单目深度之间的一致性也未显式建模，SPE 的跨视角统一性仍受单目预测质量影响。
* **统计与公平性证据强度**：结果多为单一随机种子报告，缺少均值方差与显著性检验；消融基线为组合式骨架，绝对增益幅度需谨慎解读；未与传统非学习方法做本文内直接数值对照。
* **可复现性披露不足**：关键模块与训练超参较清晰，但硬件数量、总训练时长、随机种子、数据增强细节、冻结单目模型版本及后处理参数等披露不充分，独立复现和成本估算存在障碍。
* **工程开销**：前述效率分析表明引入全部模块后推理耗时与显存占用均明显高于基线，虽然绝对开销仍可能处于可接受范围，但对实时性或资源受限部署并不友好。

### 八、可复现性与工程价值评价

论文对网络结构、SPE 计算、代价体构建、MDGE 更新公式、损失函数、输入视图数、分辨率、假设数与学习率调度等核心配置给出了较明确描述，方法层面具备较好的可复现基础。但训练算力统计、随机性控制、单目先验模型具体配置、后处理与融合参数等仍不够透明，复现成本与结果稳定性难以精确评估。工程价值方面，该方法更适合离线高精度重建或对弱纹理、非朗伯区域完整性要求较高的场景；若用于实时系统或大规模场景，需要进一步压缩单目先验推理、代价体正则化与多尺度融合开销。

### 九、总体评价与启示

本文针对学习式 MVS 对光度一致性过度依赖的核心痛点，提出了“单目度量深度先验 → 空间位置编码 → 混合特征与混合代价体 → 渐进概率体增强”的系统性方案。其创新点不在于单一模块的孤立改进，而在于把单目深度先验从辅助监督提升为跨视角几何位置输入，形成了较清晰的方法论闭环。实验覆盖两个主流基准、强基线对照与多组消融，能够支持“SPE 与 MDGE 对挑战区域有增益”的主要结论；但证据强度受限于单种子报告、组合消融基线、场景覆盖不足和算力披露不充分，尚不能据此断言其具有广泛跨域稳健性。总体而言，该方法创新性中上、实验完整性中等、可复现性中等偏下、应用潜力中高，适合作为弱纹理与非朗伯场景 MVS 改进的重要参考，但需在更多真实场景、独立复现与统计显著性检验中进一步验证。

（完）
