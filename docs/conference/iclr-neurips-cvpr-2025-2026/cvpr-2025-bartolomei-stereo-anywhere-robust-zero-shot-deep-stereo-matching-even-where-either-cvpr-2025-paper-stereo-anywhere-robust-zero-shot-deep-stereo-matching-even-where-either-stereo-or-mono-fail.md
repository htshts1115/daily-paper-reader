---
title: "Stereo Anywhere: Robust Zero-Shot Deep Stereo Matching Even Where Either Stereo or Mono Fail"
title_zh: Stereo Anywhere：即使在双目或单目失效处也鲁棒的零样本深度双目匹配
authors: "Bartolomei, Luca, Tosi, Fabio, Poggi, Matteo, Mattoccia, Stefano"
date: 2025
publication_date: 2025
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openaccess.thecvf.com/content/CVPR2025/papers/Bartolomei_Stereo_Anywhere_Robust_Zero-Shot_Deep_Stereo_Matching_Even_Where_Either_CVPR_2025_paper.pdf"
tags: ["query:stereo-depth"]
score: 8.0
evidence: 面向弱纹理区域、遮挡与非朗伯表面的鲁棒零样本双目匹配
tldr: 双目匹配在弱纹理、遮挡与非朗伯表面等区域容易失效，而单目深度先验虽泛化但缺乏几何约束，本文提出将二者耦合的双分支双目匹配框架。方法通过新颖的代价体融合机制，把立体几何约束与单目深度基础模型的上下文线索有机结合，并构建了光学错觉数据集用于评测。实验表明仅用合成数据训练的模型在多个基准上取得领先的零样本泛化结果，为困难场景下的鲁棒双目深度估计提供了新方案。
source: CVPR-2025-Accepted
selection_source: conference_retrieval
figures_json: "[{\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1418, \"height\": 775}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1783, \"height\": 553}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1870, \"height\": 247}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 1655, \"height\": 642}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 1651, \"height\": 405}, {\"url\": \"assets/figures/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 805, \"height\": 573}]"
tables_json: "[{\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/table-001.webp\", \"caption\": \"\", \"page\": 0, \"index\": 1, \"width\": 1786, \"height\": 251}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/table-002.webp\", \"caption\": \"\", \"page\": 0, \"index\": 2, \"width\": 1817, \"height\": 405}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/table-003.webp\", \"caption\": \"\", \"page\": 0, \"index\": 3, \"width\": 1789, \"height\": 543}, {\"url\": \"assets/tables/cvpr-2025-accepted/cvpr-2025-bartolomei-stereo-anywhere-robust-zero-shot-deep-stereo-matching-even-where-either-cvpr-2025-paper/table-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 849, \"height\": 339}]"
motivation: 弱纹理、遮挡与非朗伯表面会使双目匹配失效，而单目深度先验缺乏几何约束，二者需要互补融合。
method: 采用双分支架构耦合双目几何约束与单目深度基础模型先验，并提出新的代价体融合机制及光学错觉数据集MonoTrap。
result: 仅用合成数据训练即在多个基准取得领先的零样本双目匹配结果，在困难区域表现更鲁棒。
conclusion: 该工作说明融合双目几何与单目基础模型先验，可显著提升困难场景下双目深度估计的零样本泛化能力。
---

## Abstract
We introduce Stereo Anywhere, a novel stereo-matching framework that combines geometric constraints with robust priors from monocular depth Vision Foundation Models (VFMs). By elegantly coupling these complementary worlds through a dual-branch architecture, we seamlessly integrate stereo matching with learned contextual cues. Following this design, our framework introduces novel cost volume fusion mechanisms that effectively handle critical challenges such as textureless regions, occlusions, and non-Lambertian surfaces. Through our novel optical illusion dataset, MonoTrap, and extensive evaluation across multiple benchmarks, we demonstrate that our synthetic-only trained model achieves state-of-the-art results in zero-shot generalization, significantly outperforming existing solutions while showing remarkable robustness to challenging cases such as mirrors and transparencies.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
面向弱纹理区域、遮挡与非朗伯表面的鲁棒零样本双目匹配。

### 2. 核心内容
双目匹配在弱纹理、遮挡与非朗伯表面等区域容易失效，而单目深度先验虽泛化但缺乏几何约束，本文提出将二者耦合的双分支双目匹配框架。方法通过新颖的代价体融合机制，把立体几何约束与单目深度基础模型的上下文线索有机结合，并构建了光学错觉数据集用于评测。实验表明仅用合成数据训练的模型在多个基准上取得领先的零样本泛化结果，为困难场景下的鲁棒双目深度估计提供了新方案。

### 3. 对应检索需求
stereo depth estimation for occlusion weak texture and portrait bokeh scenes。

### 4. 来源与原文
- Source：CVPR-2025-Accepted
- OpenReview：[https://openaccess.thecvf.com/content/CVPR2025/html/Bartolomei_Stereo_Anywhere_Robust_Zero-Shot_Deep_Stereo_Matching_Even_Where_Either_CVPR_2025_paper.html](https://openaccess.thecvf.com/content/CVPR2025/html/Bartolomei_Stereo_Anywhere_Robust_Zero-Shot_Deep_Stereo_Matching_Even_Where_Either_CVPR_2025_paper.html)
