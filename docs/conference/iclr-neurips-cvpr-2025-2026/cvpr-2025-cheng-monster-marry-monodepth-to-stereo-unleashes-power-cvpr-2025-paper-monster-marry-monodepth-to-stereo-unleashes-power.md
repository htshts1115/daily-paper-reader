---
title: "MonSter: Marry Monodepth to Stereo Unleashes Power"
title_zh: MonSter：融合单目深度与双目立体的强大方法
authors: "Cheng, Junda, Liu, Longliang, Xu, Gangwei, Wang, Xianqi, Zhang, Zhaoxing, Deng, Yong, Zang, Jinliang, Chen, Yurui, Cai, Zhipeng, Yang, Xin"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Cheng_MonSter_Marry_Monodepth_to_Stereo_Unleashes_Power_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 8.0
evidence: 结合单目深度先验与立体匹配处理遮挡和弱纹理等病态区域
tldr: 现有立体匹配方法在遮挡、弱纹理等缺乏可靠对应线索的病态区域容易失效。本文提出MonSter方法，将单目深度估计与双目立体匹配置于双分支架构中迭代互促：利用置信度引导筛选可靠双目线索恢复单目尺度偏移，并以显式单目深度先验增强病态区域的立体匹配。实验表明这种互补机制能持续提升两类任务表现，使单目先验从粗粒度物体结构逐步演化为像素级几何信息。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1716, \"height\": 595}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 827, \"height\": 537}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 831, \"height\": 469}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1624, \"height\": 556}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 1510, \"height\": 809}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 828, \"height\": 752}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1580, \"height\": 147}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1739, \"height\": 674}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 860, \"height\": 439}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 844, \"height\": 246}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 864, \"height\": 594}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 1571, \"height\": 372}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-cheng-monster-marry-monodepth-to-stereo-unleashes-power-cvpr-2025-paper/table-007.webp\", \"caption\": \"\", \"page\": 0, \"index\": 7, \"width\": 875, \"height\": 301}]"
motivation: 现有双目立体重建在遮挡和弱纹理等缺少可靠对应线索的区域容易失败。
method: 提出双分支架构MonSter，以置信度引导实现单目深度尺度恢复和显式先验增强的双向迭代互促。
result: 实验显示该方法能有效改善遮挡和弱纹理区域的立体重建质量并持续提升两类任务表现。
conclusion: 表明融合单目先验可为困难场景下的双目深度估计提供互补增益和更稳健的像素级几何结果。
---

## Abstract
Stereo matching recovers depth from image correspondences. Existing methods struggle to handle ill-posed regions with limited matching cues, such as occlusions and textureless areas. To address this, we propose MonSter, a novel method that leverages the complementary strengths of monocular depth estimation and stereo matching. MonSter integrates monocular depth and stereo matching into a dual-branch architecture to iteratively improve each other. Confidence-based guidance adaptively selects reliable stereo cues for monodepth scale-shift recovery, and utilizes explicit monocular depth priors to enhance stereo matching at ill-posed regions. Such iterative mutual enhancement enables MonSter to evolve monodepth priors from coarse object-level structures to pixel-level geometry, fully unlocking the potential of stereo matching. As shown in Fig.2, MonSter ranks 1st across five most commonly used leaderboards --- SceneFlow, KITTI 2012, KITTI 2015, Middlebury, and ETH3D. Achieving up to 49.5% improvements over the previous best method (Bad 1.0 on ETH3D). Comprehensive analysis verifies the effectiveness of MonSter in ill-posed regions. In terms of zero-shot generalization, MonSter significantly and consistently outperforms state-of-the-art methods across the board. Code will be released upon acceptance.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
结合单目深度先验与立体匹配处理遮挡和弱纹理等病态区域。

### 2. 核心内容
现有立体匹配方法在遮挡、弱纹理等缺乏可靠对应线索的病态区域容易失效。本文提出MonSter方法，将单目深度估计与双目立体匹配置于双分支架构中迭代互促：利用置信度引导筛选可靠双目线索恢复单目尺度偏移，并以显式单目深度先验增强病态区域的立体匹配。实验表明这种互补机制能持续提升两类任务表现，使单目先验从粗粒度物体结构逐步演化为像素级几何信息。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：CVPR-2025-Accepted
- OpenReview：[https://openaccess.thecvf.com/content/CVPR2025/html/Cheng_MonSter_Marry_Monodepth_to_Stereo_Unleashes_Power_CVPR_2025_paper.html](https://openaccess.thecvf.com/content/CVPR2025/html/Cheng_MonSter_Marry_Monodepth_to_Stereo_Unleashes_Power_CVPR_2025_paper.html)
