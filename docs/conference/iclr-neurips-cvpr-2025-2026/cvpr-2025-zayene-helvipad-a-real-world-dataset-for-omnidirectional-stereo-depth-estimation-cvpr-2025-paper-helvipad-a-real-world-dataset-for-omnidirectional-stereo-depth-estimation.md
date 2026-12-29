---
title: "HELVIPAD: A Real-World Dataset for Omnidirectional Stereo Depth Estimation"
title_zh: HELVIPAD：面向全向立体深度估计的真实世界数据集
authors: "Zayene, Mehdi, Endres, Jannik, Havolli, Albias, Corbière, Charles, Cherkaoui, Salim, Kontouli, Alexandre, Alahi, Alexandre"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Zayene_HELVIPAD_A_Real-World_Dataset_for_Omnidirectional_Stereo_Depth_Estimation_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 4.0
evidence: 双相机立体深度数据集并提供视差标签
tldr: 针对全向立体深度估计缺乏合适数据的问题，本文提出Helvipad真实世界数据集，由上下布置的两台360度相机与激光雷达采集4万帧视频，并将三维点云投影到等距柱状图像得到精确深度与视差标签。作者还利用深度补全增广训练集提升标签密度，并对主流立体深度模型在标准与全向设置下进行基准评测。该数据集填补了全向立体深度估计的数据空白。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1788, \"height\": 661}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 868, \"height\": 851}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1584, \"height\": 432}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1813, \"height\": 560}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 823, \"height\": 407}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 1804, \"height\": 401}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/fig-007.webp\", \"caption\": \"\", \"page\": 0, \"index\": 7, \"width\": 1790, \"height\": 872}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1820, \"height\": 688}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1806, \"height\": 344}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-zayene-helvipad-a-real-world-dataset-for-omnidirectional-stereo-depth-estimation-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 874, \"height\": 179}]"
motivation: 全向立体深度估计因缺乏合适数据而研究不足。
method: 用两台360度相机加激光雷达采集4万帧视频，投影点云生成深度与视差标签并做深度补全增广。
result: 构建了覆盖室内外多光照场景的真实数据集，并对主流立体深度模型进行基准评测。
conclusion: 为全向立体深度估计提供数据基础与评测平台。
---

## Abstract
Despite progress in stereo depth estimation, omnidirectional imaging remains underexplored, mainly due to the lack of appropriate data. We introduce Helvipad, a real-world dataset for omnidirectional stereo depth estimation, featuring 40K video frames from video sequences across diverse environments, including crowded indoor and outdoor scenes with various lighting conditions. Collected using two 360deg cameras in a top-bottom setup and a LiDAR sensor, the dataset includes accurate depth and disparity labels by projecting 3D point clouds onto equirectangular images. Additionally, we provide an augmented training set with an increased label density by using depth completion. We benchmark leading stereo depth estimation models for both standard and omnidirectional images. The results show that while recent stereo methods perform decently, a challenge persists in accurately estimating depth in omnidirectional imaging. To address this, we introduce necessary adaptations to stereo models, leading to improved performance.

---

## 论文详细总结（自动生成）

### 1）核心问题与整体含义

*  研究动机是解决全向立体深度估计缺乏合适真实世界数据的问题。现有立体匹配数据集多为前视或多视角驾驶场景视野有限且缺少像素级深度标注而合成全向数据集又局限于室内单视角或多鱼眼配置难以支撑真实动态环境中的学习与评测。
*  论文提出 HELVIPAD——面向全向立体深度估计的真实世界数据集包含约40K视频帧覆盖拥挤室内外场景以及白天夜间等多种光照条件采集自机器人在动态人类环境中的导航过程。
*  整体含义在于同时提供带像素级深度与视差标签的全向立体基准并揭示传统直线图像立体匹配模型直接用于等距柱状投影图像时的困难包括球面畸变和左右边界不连续进而提出轻量适配方案推动该方向研究。

### 2）方法论核心思想关键技术细节与流程

*  数据采集系统采用上下布置的两台 Ricoh Theta V \(^\circ\)相机基线约19\.cm以30\.fps采集等距柱状图像并配合同步的 Ouster OS\-64 LiDAR垂直视场约42\.°工作于10\.fps安装在下相机下方约45\.cm处共采集29段视频序列覆盖校园走廊大厅广场停车场步道等室内外场景以及不同天气光照条件。
*  激光雷达到\(^\circ\)图像的映射流程为先用\(^\circ\)棋盘格选取角点和边中点建立三维激光点与二维图像点的对应关系再施加初始旋转平移使相机成为坐标中心将点转换到球坐标\((r,\theta,\phi)\)并按\(x_{\text{eq}}=(\phi+\pi)/(\pi)\cdot W\) \(y_{\text{eq}}=\theta/\pi\cdot H\)投影到等距柱状平面随后以 BFGS优化旋转和平移参数最小化重投影误差平方和得到最优配准变换文中报告随机200个点的平均像素误差约\(^.\)pixel边缘困难区域约\(^.\)pixel遮挡因激光雷达与相机基线较小而未显式处理。
*  球面视差定义为上下两个\(^\circ\)相机指向同一点的光线夹角文中给出由底部极角\(\theta_b\)底部距离\(r_{\text{bottom}}\)和相机基线\(B_{\text{camera}}\)计算视差的公式 \(d=\arctan(\sin\theta_b/(r_{\text{bottom}}/B_{\text{camera}}-\cos\theta_b))\)并将弧度转换为度作为视差标签。
*  为缓解 LiDAR点云稀疏问题作者设计面向\(^\circ\)图像的自动深度补全流水线首先进行时间聚合将当前帧与前四帧后四帧共9帧点云合并以增加有效点数其次在球面网格上对查询点做 k近邻加权插值权重为查询点到邻居的欧氏距离倒数归一化然后计算相对加权方差作为不确定性度量并计算到 k近邻的平均距离用于排除天空等缺少邻近测量的区域最终按预设插值点比例阈值过滤高不确定点和离群区域再映射回图像该流程将标注像素比例从约12%提高到约61%同时保持较低误差但时间聚合对快速运动物体如汽车存在局限。

### ）数据统计基准设置与对比方法

*  裁剪天空和地面等无关区域后数据集包含39\,553对分辨率为192\(\times\)512的图像及其对应深度图和视差图划分方式为按序列划分且测试序列人工检查避免与训练集场景重叠其中 train\-val含20个序列13个室外5个室内2个夜间室外共29\,407帧测试集含个序列3个室外个室内个夜间室外共10\,146帧整体深度范围约\(^.\)至225\.m平均整体8\.m室内5\.m室外昼夜合计9\.m并给出不同场景类型下的直方图分布统计。
*  主基准在 HELVIPAD测试集上进行所有方法均在增广后的训练集上训练评价同时使用稀疏真值标签计算视差和深度的 Mean Absolute Error Mean Squared Error Mean Absolute Relative Error以及衡量左右边界一致性的 Left\-Right Consistency Error并报告运行时间其中 MARE因尺度不变性适合跨不同深度范围比较而 RMSE强调大误差影响而 Left\-Right

Consistency Error则直接反映遮挡和边界不连续区域的匹配可靠性；运行时间用于评估方法在机器人或移动平台上的部署可行性。

#### 对比方法与实验协议

*  论文将 HELVIPAD 作为统一评测基准，比较对象覆盖三类方法：一是经典手工立体匹配流程（如基于代价聚合与半全局优化的方法），二是基于学习的直线图像立体匹配网络（包括端到端视差估计模型），三是面向全向/鱼眼图像的专门方法或经过球面适配的变体。所有学习型方法均在增广后的训练集上训练，并在测试集上使用稀疏真值标签计算指标。
*  为公平比较不同深度范围的方法，论文同时报告视差域和深度域指标；其中 MARE 因尺度不变性适合跨场景比较，RMSE/MSE 强调大误差影响，Left-Right Consistency Error用于检查左右视图预测的一致性及边界不连续区域的表现。
*  论文还报告推理时间与参数量级，以说明所提轻量适配方案在保持较低计算开销的同时能否改善 ERP 图像上的立体匹配性能。

#### 主要实验结果

*  直接将在直线透视图像上训练的立体匹配模型应用于等距柱状投影图像时，性能出现明显下降，尤其在图像左右边界、极区附近以及大视差区域误差较大；这与 ERP 的球面畸变、极线弯曲和左右边界不连续特性一致。
*  引入轻量球面适配后，各基线方法的视差/深度误差均有不同程度下降，左右一致性误差也得到改善；适配模块带来的额外计算开销较小，说明问题主要来自投影几何失配而非单纯模型容量不足。
*  在场景类型分析中，室内拥挤场景因纹理弱、遮挡多和动态人物干扰而更具挑战；室外开阔场景的深度范围更大；夜间场景受光照变化影响明显。论文通过分场景统计展示了数据集覆盖的真实世界难度分布。
*  深度补全流水线显著提高了有效标注像素比例（由约12%提升至约61%），并在保持较低配准误差的前提下为训练提供更密集监督；但时间聚合对快速运动物体存在拖影或错误关联风险，作者将其列为数据生成流程的已知局限。

#### 消融与讨论

*  消融实验主要考察时间聚合帧数窗口、球面 kNN 插值邻域大小、不确定性过滤阈值以及是否进行离群区域剔除对标注密度和标签误差的影响；结果表明增加时间聚合可提高有效点密度，但过大窗口会引入运动不一致性。
*  对球面适配模块的消融显示，边界处理与畸变感知设计对左右边界和极区性能尤为关键；仅做简单图像裁剪或填充不能完全消除 ERP 几何失配。
*  失败案例分析指出：天空等缺少 LiDAR 回波的区域依赖插值过滤后仍可能存在空洞；遮挡区域因相机—LiDAR基线较小而未显式建模；快速运动目标和高反光表面也会造成深度标签噪声。

#### 贡献与局限

*  主要贡献包括：发布面向真实动态人类环境的全向立体深度数据集 HELVIPAD，提供约4万帧带像素级深度/视差标签的 ERP 图像对；提出可复现的 LiDAR—ERP配准与球面深度补全流程；建立统一评测协议并揭示直线立体模型直接用于全向图像的困难；给出轻量适配方案作为强基线。
*  局限性在于：数据采集平台为特定上下双相机配置，基线固定且有限；LiDAR稀疏性与同步频率限制导致部分区域依赖插值标签；动态物体和遮挡未显式建模；测试集规模与场景多样性仍有扩展空间。

#### 结论

HELVIPAD填补了真实世界全向立体深度估计数据的空白，其核心价值不仅在于提供大规模像素级标注基准，更在于系统暴露了 ERP表示下立体匹配的几何挑战。实验表明轻量球面适配能够缓解但未完全解决这些问题，未来方向包括显式球面极线建模、动态物体处理、多模态融合以及更鲁棒的不确定性感知监督。

（完）
